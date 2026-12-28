"""OT (Only towards) | research compiler, WX3.1-compatible plans. Use .ot or legacy .wx3 files."""
import argparse
from pathlib import Path
import re
import sys

from legacy import wx3
from legacy.front.translate import translate

_TOKEN = re.compile(r'[ \t]+|->|\$(?:[A-Za-z_][A-Za-z0-9_]*)?|[A-Za-z_][A-Za-z0-9_]*|[0-9]+|[(),:=]')
_ARITY = dict(not_=1, mux=3, nand=2, and_=2, or_=2, xor=2, eq=2, lt=2, wide=2, add=2)
_ARITY = {name.rstrip('_'): count for name,count in _ARITY.items()}


class Line:
    def __init__(self, no, src):
        self.no, self.tokens, self.pos = no, [], 0
        off = 0
        while off < len(src):
            m = _TOKEN.match(src,off)
            if not m:
                self.fail(f'unrecognized character at column {off+1}')
            off = m.end()
            if not m[0].isspace():
                self.tokens.append(m[0])

    def fail(self, reason):
        raise wx3.Reject('SYNTAX',f'line {self.no}, token {self.pos+1}: {reason}')

    def peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def take(self, expected=None):
        s = self.peek()
        if s is None or (expected is not None and s != expected):
            self.fail(f'expected {expected or "token"}, got {s}')
        self.pos += 1
        return s

    def accept(self, token):
        if self.peek() == token:
            self.take()
            return True
        return False

    def name(self):
        s = self.take()
        if s in ('true','false','unknown') or not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]{0,47}',s):
            self.fail(f'invalid name {s}')
        return s

    def number(self):
        s = self.take()
        if not re.fullmatch(r'0|[1-9][0-9]{0,2}',s):
            self.fail('expected an unsigned decimal')
        return int(s)

    def kind(self):
        s = self.take()
        if s not in wx3.WIDTH:
            self.fail(f'unknown type {s}')
        return s

    def names(self, typed=False):
        self.take('(')
        xs = []
        if self.accept(')'):
            return xs
        while True:
            k = self.name()
            if typed:
                self.take(':')
                xs.append([k,self.kind()])
            else:
                xs.append(k)
            if not self.accept(','):
                self.take(')')
                return xs

    def expr(self, scope='normal', depth=0):
        if depth > 64:
            self.fail('expression depth exceeds 64')
        t = self.peek()
        if t in ('true','false'):
            return self.take() == 'true'
        if t and t.startswith('$'):
            if scope == 'single' and t == '$' or scope == 'joint' and len(t)>1:
                return self.take()
            self.fail('placeholder outside its expectation')
        op = self.name()
        if not self.accept('('):
            return op
        if op == 'lit':
            kind = self.kind()
            self.take(',')
            val = self.take() == 'true' if kind == 'bool' and self.peek() in ('true','false') else self.number()
            node = [op,kind,wx3.checkval(kind,val,'lit')]
        elif op == 'bit':
            x = self.expr(scope,depth+1)
            self.take(',')
            node = [op,x,self.number()]
        else:
            if op not in _ARITY:
                self.fail(f'unsupported operator {op}')
            node = [op]
            for i in range(_ARITY[op]):
                if i:
                    self.take(',')
                node.append(self.expr(scope,depth+1))
        self.take(')')
        return node

    def expectation(self, scope):
        if self.accept('expect') and not self.accept('unknown'):
            return self.expr(scope)
        return None

    def statement(self, ir):
        word = self.take()
        if not ir:
            if word not in ('ot','wx3'):
                self.fail('expected ot header (or legacy wx3)')
            ir.update(version='WX3',inputs=self.names(True),let=[],outputs=[],keep=[])
        elif word in ('let','out'):
            if word == 'let' and ir['outputs']:
                self.fail('let must precede outputs')
            k = self.name()
            self.take('=')
            ir['let' if word == 'let' else 'outputs'].append([k,self.expr()])
        elif word == 'keep':
            item = {'name':self.name()}
            self.take('as')
            item['as'] = self.name()
            self.take('->')
            item['output'] = self.name()
            item['level'] = self.take()
            if self.accept('old'):
                item['old'] = self.names()
            self.take('is')
            item['meaning'] = self.expr()
            value = self.expectation('single')
            if value is not None:
                item['outer'] = value
            ir['keep'].append(item)
        elif word == 'joint':
            keys = self.names()
            self.take('->')
            output = self.name()
            outer = self.expectation('joint')
            ir.setdefault('joint',[]).append(dict(points=keys,output=output,outer=outer))
        else:
            self.fail(f'unknown statement {word}')
        if self.peek() is not None:
            self.fail(f'extra token {self.peek()}')


def parse(text):
    wx3.require(type(text) is str and text.isascii() and len(text)<=131072,
                'SOURCE','ASCII text up to 128 KiB')
    ir = {}
    for no,line in enumerate(text.replace('\r\n','\n').replace('\r','\n').split('\n'),1):
        source = line.partition('#')[0]
        if source.strip(' \t'):
            Line(no,source).statement(ir)
    wx3.validate(ir)
    return ir


def _load(path, limit=131072):
    with Path(path).open('rb') as f:
        raw = f.read(limit+1)
    wx3.require(len(raw)<=limit,'FILE_LIMIT',limit)
    return raw.decode('utf-8-sig')


def read(src_path,meta=None):
    ext = Path(src_path).suffix.lower()
    if ext in ('.ot','.wx3','.json'):
        wx3.require(meta is None,'META','only for py/js/cs/sql')
        text = _load(src_path)
        if ext in ('.ot','.wx3'):
            return parse(text)
        src = wx3.loads(text)
        wx3.validate(src)
        return src
    wx3.require(ext in ('.py','.js','.cs','.sql'),'EXTENSION',ext)
    wx3.require(meta is not None,'META','--meta required')
    obj = meta if type(meta) is dict else wx3.loads(_load(meta,65536))
    return translate(ext[1:],_load(src_path,8192),obj)


def execute(args):
    cmd = args.command
    for arg,needed in [('data',cmd in ('run','trace','probe')),('force',cmd=='probe'),('plan',cmd=='replay')]:
        wx3.require((getattr(args,arg) is not None)==needed,'OPTION',
                    '--'+arg+(' required' if needed else ' not applicable'))
    ir = read(args.file,args.meta)
    if cmd == 'ir':
        return ir,0
    if cmd == 'check':
        result = wx3.diagnose(ir)
        failures = {r['status'] for r in result['reports']+result['joint_reports']} - {'OK'}
        return result,0 if not failures else 2 if failures=={'OUTER_UNSPECIFIED'} else 3
    if cmd == 'replay':
        plan = wx3.restore(ir,wx3.loads(_load(args.plan,16777216)))
    else:
        plan = wx3.compile_program(ir)
    if cmd == 'compile':
        return plan,0
    if cmd in ('run','trace','probe'):
        values = wx3.loads(args.data)
        if cmd == 'probe':
            return wx3.intervene(plan,values,wx3.loads(args.force)),0
        result = wx3.run(plan,values)
        return (result['outputs'] if cmd == 'run' else result),0
    invoke = wx3.bind(plan)
    return [{'inputs':x,**invoke(x)} for x in wx3.all_rows(plan['inputs'])],0


def main():
    parser = argparse.ArgumentParser(prog='ot',description=__doc__)
    parser.add_argument('--version',action='version',version='OT (Only towards) | WX3.1 compatible')
    parser.add_argument('command',choices='ir check compile run trace probe truth replay'.split())
    parser.add_argument('file')
    for option in ('meta','data','force','plan'):
        parser.add_argument('--'+option)
    args = parser.parse_args()
    try:
        value,rc = execute(args)
        sys.stdout.buffer.write((wx3.enc(value)+'\n').encode('utf-8'))
        return rc
    except (ValueError,OSError,RecursionError,OverflowError) as exc:
        code = exc.code if isinstance(exc,wx3.Reject) else 'INPUT'
        why = exc.detail if isinstance(exc,wx3.Reject) else str(exc)
        err = wx3.enc(dict(code=code,detail=why))+'\n'
        sys.stderr.buffer.write(err.encode('utf-8','backslashreplace'))
        return 2 if code=='OUTER_UNSPECIFIED' else 3 if code in {
            'NOT_ANCESTOR','INEFFECTIVE','WRONG_RESPONSE','BYPASS','JOINT_RESPONSE'} else 1


if __name__ == '__main__':
    sys.exit(main())
