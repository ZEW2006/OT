"""Translate four finite, pure source subsets to WX3. The translator never executes input."""
import ast
from copy import deepcopy
import re


_WIDTH = {"bool": 1, "u2": 2, "u3": 3, "u4": 4}
_RESERVED = set("""
    arguments as async await base bool break byte case catch class checked const continue
    debugger decimal default delegate delete do double else enum eval event explicit
    export extends extern false finally fixed float for foreach from function goto
    if implements implicit import in instanceof int interface internal is let long
    namespace native new null object operator out override package params private
    protected public readonly ref return run sbyte sealed select short sizeof stackalloc
    static string struct super switch this throw true try typeof uint ulong unchecked
    unsafe ushort using var virtual void volatile while with yield
    all alter always analyze and asc attach autoincrement before begin between
    by cascade cast check collate column commit conflict constraint create cross
    current_date current_time current_timestamp database deferrable deferred desc
    detach distinct drop each end escape except exclude exclusive exists explain
    fail filter first following foreign generated glob group groups having ignore
    immediate index indexed initially inner insert instead intersect into join key
    last like limit match natural no not nothing nulls of offset on or order others
    outer over partition plan pragma preceding primary query raise range recursive
    references regexp reindex release rename replace restrict rollback row rows
    savepoint set table temp temporary then ties to transaction trigger unbounded
    union unique update vacuum values view when where window without
""".split())


def _require(test, why):
    if not test:
        raise ValueError(why)


def _name(s):
    _require(type(s) is str and re.fullmatch("[a-z][a-z0-9_]{0,39}", s)
             and s not in _RESERVED, f"invalid or reserved identifier {s!r}")
    return s


def _py_expr(n):
    if isinstance(n, ast.Name):
        return _name(n.id)
    if isinstance(n, ast.Constant) and type(n.value) in (bool, int):
        return n.value
    if isinstance(n, ast.BoolOp):
        op = "and" if isinstance(n.op, ast.And) else "or"
        x = _py_expr(n.values[0])
        for y in n.values[1:]:
            x = (op, x, _py_expr(y))
        return x
    if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.Not):
        return ("not", _py_expr(n.operand))
    if isinstance(n, ast.IfExp):
        return ("mux", _py_expr(n.test), _py_expr(n.body), _py_expr(n.orelse))
    if isinstance(n, ast.Compare) and len(n.ops) == 1:
        op = {ast.Lt: "lt", ast.Eq: "eq", ast.NotEq: "ne"}.get(type(n.ops[0]))
        if op:
            return (op, _py_expr(n.left), _py_expr(n.comparators[0]))
    if isinstance(n, ast.BinOp):
        op = {ast.Add: "+", ast.BitAnd: "&", ast.RShift: ">>"}.get(type(n.op))
        if op:
            return (op, _py_expr(n.left), _py_expr(n.right))
    raise ValueError(f"unsupported Python expression at line {n.lineno}")


def _python(text):
    try:
        t = ast.parse(text)
    except SyntaxError as e:
        raise ValueError(f"Python syntax at {e.lineno}:{e.offset}") from None
    _require(len(t.body) == 1 and isinstance(t.body[0], ast.FunctionDef), "one Python function required")
    fn = t.body[0]
    a = fn.args
    _require(fn.name == "run" and not (fn.decorator_list or fn.returns or getattr(fn, "type_params", [])
             or a.posonlyargs or a.kwonlyargs or a.defaults or a.vararg or a.kwarg
             or any(x.annotation for x in a.args)), "Python function header")
    args = [_name(x.arg) for x in a.args]
    lets = []
    for item in fn.body[:-1]:
        _require(isinstance(item, ast.Assign) and len(item.targets) == 1
                 and isinstance(item.targets[0], ast.Name), f"Python binding at line {item.lineno}")
        lets.append((_name(item.targets[0].id), _py_expr(item.value)))
    ret = fn.body[-1]
    _require(isinstance(ret, ast.Return) and isinstance(ret.value, ast.Dict), "return a dictionary")
    outputs = []
    for key, val in zip(ret.value.keys, ret.value.values):
        _require(isinstance(key, ast.Constant), "literal output name")
        outputs.append((_name(key.value), _py_expr(val)))
    return args, lets, outputs


# Parenthesized operators avoid dependence on language-specific precedence.
_TOK = re.compile(r"[ \t\r\n]+|[A-Za-z_][A-Za-z_0-9]*|[0-9][A-Za-z_0-9]*|"
                  r"===|!==|==|!=|&&|\|\||>>|[(){};,:=!?<+&*]")
_OPS = {
    "cs": {"&&": "and", "||": "or", "==": "eq", "!=": "ne"},
    "js": {"&&": "and", "||": "or", "===": "eq", "!==": "ne"},
    "sql": {"AND": "and", "OR": "or", "=": "eq", "!=": "ne"},
}


class _Reader:
    def __init__(self, lang, text):
        self.lang = lang
        self.tokens = []
        i = 0
        while i < len(text):
            m = _TOK.match(text, i)
            _require(m, f"{lang} invalid token at offset {i}")
            tok = m[0]
            if not tok.isspace():
                self.tokens.append(tok)
            elif lang == "sql" and self.tokens[-1:] == [":"]:
                raise ValueError("SQLite named parameter must be one token")
            elif lang == "js" and self.tokens[-1:] == ["return"]:
                _require("\n" not in tok and "\r" not in tok, "JS automatic semicolon after return")
            i = m.end()
        self.i = 0

    def next(self):
        return self.tokens[self.i] if self.i < len(self.tokens) else "<EOF>"

    def take(self, expected=None):
        token = self.next()
        _require(token != "<EOF>" and (expected is None or token == expected),
                 f"{self.lang} token {self.i+1}: expected {expected}, got {token}")
        self.i += 1
        return token

    def consume(self, token):
        if self.next() == token:
            self.take()
            return True
        return False

    def comma_list(self, read):
        xs = [read()]
        while self.consume(","):
            xs.append(read())
        return xs

    def expr(self, depth=0):
        _require(depth <= 48, "expression too deep")
        sql = self.lang == "sql"

        def sub():
            return self.expr(depth+1)

        if not self.consume("("):
            s = self.take()
            if re.fullmatch(r"0|[1-9][0-9]?", s):
                return int(s)
            if s in (("TRUE", "FALSE") if sql else ("true", "false")):
                return s.lower() == "true"
            return _name(s)
        if self.consume("NOT" if sql else "!"):
            result = ("not", sub())
        elif sql and self.consume("CASE"):
            self.take("WHEN")
            guard = sub()
            self.take("THEN")
            yes = sub()
            self.take("ELSE")
            result = ("mux", guard, yes, sub())
            self.take("END")
        else:
            a = sub()
            if not sql and self.consume("?"):
                b = sub()
                self.take(":")
                result = ("mux", a, b, sub())
            elif self.next() != ")":
                op = self.take()
                token = {"+": "+", "&": "&", ">>": ">>", "<": "lt", **_OPS[self.lang]}.get(op)
                _require(token, f"{self.lang} unsupported operator {op}")
                result = (token, a, sub())
            else:
                result = a
        self.take(")")
        return result

    def function(self, inputs):
        cs = self.lang == "cs"
        for token in ("public static class Program { public static object Run" if cs else "function run").split():
            self.take(token)
        self.take("(")
        for i, (name, kind) in enumerate(inputs):
            if i:
                self.take(",")
            if cs:
                self.take("bool" if kind == "bool" else "int")
            self.take(name)
        self.take(")")
        self.take("{")
        lets = []
        while self.consume("var" if cs else "const"):
            key = _name(self.take())
            self.take("=")
            lets.append((key, self.expr()))
            self.take(";")
        self.take("return")
        if cs:
            self.take("new")
        self.take("{")

        def field():
            name = _name(self.take())
            self.take("=" if cs else ":")
            return name, self.expr()

        outputs = self.comma_list(field)
        self.take("}")
        self.take(";")
        self.take("}")
        if cs:
            self.take("}")
        return [x[0] for x in inputs], lets, outputs

    def sql(self):
        # Each CTE projects the preceding row plus exactly one new value.
        self.take("WITH")
        prev = _name(self.take())
        self.take("AS")
        self.take("(")
        self.take("SELECT")

        def param():
            self.take(":")
            key = _name(self.take())
            self.take("AS")
            self.take(key)
            return key

        args = self.comma_list(param)
        self.take(")")
        lets, stages = [], {prev}
        while self.consume(","):
            key = _name(self.take())
            _require(key not in stages, "duplicate CTE")
            stages.add(key)
            for token in ("AS","(","SELECT","*",","):
                self.take(token)
            value = self.expr()
            self.take("AS")
            lets.append((_name(self.take()), value))
            self.take("FROM")
            self.take(prev)
            self.take(")")
            prev = key
        self.take("SELECT")

        def field():
            value = self.expr()
            self.take("AS")
            return _name(self.take()), value

        outputs = self.comma_list(field)
        self.take("FROM")
        self.take(prev)
        self.take(";")
        return args, lets, outputs

    def read(self, inputs):
        result = self.sql() if self.lang == "sql" else self.function(inputs)
        _require(self.i == len(self.tokens), f"{self.lang} trailing content")
        return result

def _unsigned(kind):
    _require(kind in ("u2","u3","u4"), f"expected unsigned integer, got {kind}")
    return _WIDTH[kind]


def _literal(n, kind):
    _require(type(n) is int and 0 <= n < 2**_unsigned(kind), f"invalid {kind} literal {n!r}")
    return ["lit",kind,n], kind


def _pair(a, b, env, depth):
    if type(a) is int:
        y, kind = _lower(b, env, depth)
        x, _ = _literal(a, kind)
    else:
        x, kind = _lower(a, env, depth)
        if type(b) is int:
            y, _ = _literal(b, kind)
        else:
            y, other = _lower(b, env, depth)
            _require(kind == other, f"incompatible types {kind}, {other}")
    return x, y, kind


def _op(expr, name):
    return type(expr) is tuple and expr[0] == name


def _lower(raw, env, depth=0):
    _require(depth <= 48, "expression too deep")
    if type(raw) is str:
        _require(raw in env, f"unbound name {raw}")
        return raw, env[raw]
    if type(raw) is bool:
        return raw, "bool"
    _require(type(raw) is tuple, "integer literal without width context")
    op, a, *rest = raw
    if op == "not":
        x, t = _lower(a, env, depth+1)
        _require(t == "bool", "not requires bool")
        return ["not",x], "bool"
    if op == "mux":
        x, t = _lower(a, env, depth+1)
        _require(t == "bool", "condition requires bool")
        y, z, k = _pair(*rest, env, depth+1)
        return ["mux",x,y,z], k
    b, = rest
    if op == "eq" and _op(a, "&") and _op(a[1], ">>"):
        _require(type(a[2]) is type(b) is int and a[2] == b == 1, "bit requires & 1 == 1")
        _, value, idx = a[1]
        x, k = _lower(value, env, depth+1)
        _require(type(idx) is int and 0 <= idx < _unsigned(k), "bit index outside width")
        return ["bit",x,idx], "bool"
    if op == "&" and _op(a, "+"):
        x, y, k = _pair(a[1], a[2], env, depth+1)
        _require(type(b) is int and b == 2**_unsigned(k)-1, "mask must match operand width")
        return ["add",x,y], k
    _require(op not in ("&",">>"), "unsupported mask or shift")
    x, y, t = _pair(a, b, env, depth+1)
    if op in ("and","or"):
        _require(t == "bool", f"{op} requires bool")
        return [op,x,y], "bool"
    if op == "ne":
        return (["xor",x,y] if t == "bool" else ["not",["eq",x,y]]), "bool"
    if op in ("eq","lt"):
        if op == "lt":
            _unsigned(t)
        return [op,x,y], "bool"
    _require(op == "+", "unsupported operator")
    w = _unsigned(t)
    _require(w < 4, "addition exceeds u4; explicit width mask required")
    return ["wide",x,y], f"u{w+1}"


def _calc(e, env, depth=0):
    """Evaluate typed WX3 expressions for local meaning contracts, with both branches checked."""
    _require(depth <= 64, "contract too deep")
    if type(e) is str:
        _require(e in env, f"unbound contract variable {e}")
        return env[e]
    if type(e) is bool:
        return "bool", e
    _require(type(e) is list and 2 <= len(e) <= 4 and type(e[0]) is str, "contract expression")
    op, a, *rest = e
    if op == "lit":
        _require(len(rest) == 1, "literal arity")
        _literal(rest[0], a)
        return a, rest[0]
    kind, x = _calc(a, env, depth+1)
    if op == "not":
        _require(not rest and kind == "bool", "contract not")
        return "bool", not x
    if op == "bit":
        _require(len(rest) == 1 and type(rest[0]) is int and 0 <= rest[0] < _unsigned(kind),
                 "contract bit")
        return "bool", bool(x >> rest[0] & 1)
    _require(len(rest) == (2 if op == "mux" else 1), "contract arity")
    other, y = _calc(rest[0], env, depth+1)
    if op == "mux":
        last, z = _calc(rest[1], env, depth+1)
        _require(kind == "bool" and last == other, "contract branch types")
        return other, y if x else z
    _require(kind == other, "contract operand types")
    if op == "eq":
        return "bool", x == y
    if op in ("lt","add","wide"):
        w = _unsigned(kind)
        if op == "lt":
            return "bool", x < y
        if op == "add":
            return kind, (x + y) % (2**w)
        _require(w < 4, "contract wide exceeds u4")
        return f"u{w+1}", x + y
    _require(kind == "bool" and op in ("and","or","nand","xor"), f"contract operation {op}")
    return "bool", {"and": x and y, "or": x or y, "nand": not (x and y), "xor": x != y}[op]


def _check_contracts(inputs, lets, env, outputs, keep):
    names = [n for n, _ in inputs]
    declared = set()
    for c in keep:
        _require(type(c) is dict and set(c) == {"name","as","meaning","output","level","old","outer"},
                 "contract fields")
        point = _name(c["name"])
        _name(c["as"])
        _require(point in env and point not in names, f"missing local binding {point}")
        _require(c["output"] in outputs, "missing named output")
        key = point, c["output"]
        _require(key not in declared, "duplicate contract")
        declared.add(key)
        _require(c["level"] in ("path","effect","response","barrier"), "contract level")
        old = c["old"]
        _require(type(old) is list and old and all(n in names for n in old)
                 and len(set(old)) == len(old), "contract old inputs")
        outer = {n:(kind, False if kind == "bool" else 0) for n,kind in inputs if n not in old}
        outer["$"] = env[point], False if env[point] == "bool" else 0
        _require(_calc(c["outer"], outer)[0] == outputs[c["output"]], "outer result type")
    if not keep:
        return
    for i in range(1 << sum(_WIDTH[t] for _,t in inputs)):
        values = {}
        for name, t in inputs:
            width = _WIDTH[t]
            value = i % (1 << width)
            i >>= width
            values[name] = t, bool(value) if t == "bool" else value
        actual = dict(values)
        for name, expr in lets:
            actual[name] = _calc(expr, actual)
        for c in keep:
            wanted = _calc(c["meaning"], values)
            _require(wanted == actual[c["name"]], f"meaning mismatch for {c['name']} at {values}")


def translate(lang, text, meta):
    """Parse source into JSON-compatible WX3. Raise ValueError on unsupported inputs.

    'meaning' is checked against the parsed local on every allowed input.
    Output response under interventions and path/barrier enforcement belong to the WX3 compiler.
    """
    _require(lang in ("py","js","cs","sql"), "lang must be py, js, cs or sql")
    _require(type(text) is str and text.isascii() and 1 <= len(text) <= 8192, "ASCII source up to 8 KiB")
    _require(type(meta) is dict and set(meta) == {"inputs","outputs","keep"}, "metadata fields")
    inputs, outputs, keep = meta["inputs"], meta["outputs"], meta["keep"]
    _require(type(inputs) is list and 1 <= len(inputs) <= 8, "input list")
    env = {}
    for pair in inputs:
        _require(type(pair) is list and len(pair) == 2, "input declaration")
        name, kind = pair
        _require(_name(name) not in env and type(kind) is str and kind in _WIDTH, "input type or name")
        env[name] = kind
    _require(sum(_WIDTH[t] for t in env.values()) <= 8, "more than 8 input bits")
    _require(type(outputs) is list and 1 <= len(outputs) <= 32
             and len({_name(s) for s in outputs}) == len(outputs), "output list")
    _require(type(keep) is list and len(keep) <= 32, "contract list")
    try:
        args, raw_lets, raw_outputs = _python(text) if lang == "py" else _Reader(lang,text).read(inputs)
        _require(args == list(env), "parameter order or names")
        _require(len(raw_lets) <= 64, "too many local bindings")
        _require([y for y,_ in raw_outputs] == outputs, "output order or names")
        lets, out, types = [], [], {}
        for name, raw in raw_lets:
            _require(name not in env, f"duplicate binding {name}")
            expr, env[name] = _lower(raw, env)
            lets.append([name,expr])
        for name, raw in raw_outputs:
            expr, types[name] = _lower(raw, env)
            out.append([name,expr])
        _check_contracts(inputs, lets, env, types, keep)
        return {"version":"WX3","inputs":deepcopy(inputs),"let":lets,"outputs":out,"keep":deepcopy(keep)}
    except RecursionError:
        raise ValueError("source or metadata too deeply nested") from None



def _main():
    import argparse
    import json

    def unique(pairs):
        result = {}
        for key, val in pairs:
            _require(key not in result, f"duplicate metadata key {key}")
            result[key] = val
        return result

    cli = argparse.ArgumentParser(description="Parse one finite source file into WX3 JSON")
    cli.add_argument("lang", choices=["py","js","cs","sql"])
    cli.add_argument("source")
    cli.add_argument("meta")
    args = cli.parse_args()
    try:
        with open(args.source,"rb") as f:
            source = f.read(8193).decode("ascii")
        with open(args.meta,"rb") as f:
            data = f.read(65537)
        _require(len(data) <= 65536, "metadata exceeds 64 KiB")
        meta = json.loads(data.decode("utf-8"), object_pairs_hook=unique)
        print(json.dumps(translate(args.lang,source,meta), indent=2))
    except (OSError, ValueError, RecursionError) as e:
        cli.exit(2, f"rejected: {e}\n")


if __name__ == "__main__":
    _main()
