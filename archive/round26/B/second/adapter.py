"""Optional Q37 transport adapter. Never infer the new domain on an old Boolean source."""
from pathlib import Path
import json,sys
R=Path(__file__).resolve().parent
sys.path[:0]=[str(R/'q37'),str(R.parent/'freeze-01/isolated/fresh')]
import wire
from wx26 import build

class TooLong(Exception):pass

def token(s):
    if len(s.lstrip('-'))>64:raise TooLong()
    return int(s)

def read(line):
    try:
        tree=json.loads(line,parse_int=token)
    except TooLong:
        return dict(status='UNKNOWN',path='$',reason='INTEGER_TOKEN_LIMIT',events=[])
    except json.JSONDecodeError:
        return dict(status='REJECT',path='$',reason='JSON',events=[])
    except RecursionError:
        return dict(status='UNKNOWN',path='$',reason='DEPTH',events=[])
    return wire.run(tree)

def translate(lang,text):
    if lang=='q37':
        return read(text)
    return build(lang,text)

if __name__=='__main__':
    if sys.argv[1:]==['--q37']:
        for line in sys.stdin:
            print(json.dumps(read(line),ensure_ascii=False))
    elif len(sys.argv)==2:
        p=Path(sys.argv[1])
        with p.open('rb') as f:raw=f.read(8193)
        if len(raw)>8192: raise SystemExit('8 KiB')
        if p.suffix.lower() not in ('.py','.cs','.js','.sql'):raise SystemExit('Use --q37 for new expressions')
        sys.stdout.buffer.write(translate(p.suffix[1:].lower(),raw.decode('utf8'))['source'].encode())
    else: raise SystemExit('adapter.py FILE | adapter.py --q37 < input.jsonl')
