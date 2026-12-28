"""Verify the published archive without network access."""
import csv
import hashlib
import pathlib
from collections import Counter
from download import manifest

base = pathlib.Path(__file__).resolve().parent
def read_csv(name):
    with (base / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f))[1:]

def require(ok, message):
    if not ok:
        raise ValueError(message)

def main():
    n = 0
    for line in (base / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        path = (base / name).resolve()
        require(base in path.parents and hashlib.sha256(path.read_bytes()).hexdigest() == digest, name)
        n += 1
    q = read_csv("plan/tables/agenda38.csv")
    require([row[0] for row in q] == [f"Q{i:02}" for i in range(1, 39)], "agenda sequence")
    require(Counter(row[2] for row in q) == {"已解决": 9, "部分解决": 23, "尚未解决": 3, "已被证伪": 3}, "agenda counts")
    events = read_csv("plan/tables/checks.csv")
    require({r[0] for r in events} == {f"{t}{i+1:03}" for t, count in zip("ABC", (32,32,45)) for i in range(count)} and len(events) == 109, "research checkpoints")
    require(len(read_csv("journal/tables/contents.csv")) == 51, "journal entries")
    require(len(read_csv("journal/tables/sources.csv")) == 114, "journal sources")
    require(len(read_csv("studies/formulas/Formulas.csv")) == 82, "formula groups")
    require(len(dict(manifest())) == 53, "release packages")
    print(f"OK {n} files, 38 agenda items, 109 checkpoints, 51 entries, 114 sources, 82 formula groups, 53 package references")

if __name__ == "__main__":
    main()
