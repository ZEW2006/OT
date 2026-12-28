"""Optional extraction from the supplied historical B archive. Public program has no such dependency."""
from pathlib import Path
import json
from collections import Counter
base = Path(__file__).resolve().parents[1]
root = base.parents[1]/"second"
compact = lambda x: json.dumps(x,ensure_ascii=True,separators=(",",":"))
def save(path, data):
    text = "".join(compact(d)+"\n" for d in data)
    out = base/"check"/path
    if out.exists():
        assert out.read_text(encoding="utf8")==text
    else:
        out.write_text(text,encoding="utf8",newline="\n")
    print(path,len(data),len(text))
data = [json.loads(s) for s in (root/"q37"/"trials.jsonl").read_text(encoding="utf8").splitlines()]
assert len(data)==5030 and all(r["expected"]==r["actual"] for r in data)
save("old.jsonl",[[r["tree"],r["expected"]] for r in data])
extra = json.loads((root/"q37-boundaries.json").read_text(encoding="utf8"))["examples"]
assert len(extra)==13 and all(r["expected"]==r["actual"]["status"] for r in extra.values())
save("edge.jsonl",[[label,r["tree"],r["actual"]] for label,r in extra.items()])
print("prior counts",Counter(r["actual"]["status"] for r in data),Counter(r["actual"]["status"] for r in extra.values()))
