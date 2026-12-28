"""Independent read-only check for Weixiang 26, A016 / B020. Python 3.10+."""
import argparse
import collections
import csv
import functools
import hashlib
import itertools
import json
from pathlib import Path
import struct

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("root", type=Path, help="Path to the WX26 working copy")
root = parser.parse_args().root.resolve(strict=True)
if not __debug__:
    raise RuntimeError("Run without -O")
A = root / "A" / "R26-A"
B = root / "B" / "R26-B"
PA = A / "phase2"
PB = B / "second"


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manifests():
    for base in (A, B):
        lines = (base.parent / "MANIFEST.sha256").read_text(encoding="utf-8-sig").splitlines()
        for line in lines:
            assert digest(base.parent / line[66:]) == line[:64], line[66:]
        print("original manifest", base.name, len(lines))
    for base in (PA, PB):
        result = load(base / "result.json")
        assert set(result) == set(load(base.parents[1] / "shared/result-template.json"))
        assert set(result["sha256"]) == set(result["evidence_files"])
        for path, expected in result["sha256"].items():
            assert digest(base / path) == expected, path
        print("result digests", base.name, len(result["sha256"]))
    before = load(PB / "freeze-before.json")
    actual = {p.relative_to(B.parent).as_posix(): digest(p)
              for p in (B / "freeze-01").rglob("*") if p.is_file()}
    assert before == actual
    bundle = load(PB / "manifest-second.json")
    for name, entry in bundle.items():
        assert digest(PB / name) == entry["sha256"]
        assert (PB / name).stat().st_size == entry["bytes"]
    print("B frozen", len(before), "B second manifest (excluding itself)", len(bundle))


def essential(n):
    """Truth tables that depend on every input."""
    return {x for x in range(1 << (1 << n))
            if all(any(((x >> i) ^ (x >> (i ^ (1 << j)))) & 1 for i in range(1 << n))
                   for j in range(n))}


def compose(n, extra, inner, outer):
    """Use the actual row order. Also compute both interventions independently."""
    f = target = 0
    response = [0, 0]
    for i in range(1 << n):
        j = (i % (1 << extra)) | ((i >> (1 + extra)) << extra)
        v = (inner >> j) & 1
        f |= v << i
        for u in range(2):
            bit = (outer >> (u + 2 * ((i >> extra) & 1))) & 1
            response[u] |= bit << i
            if u == v:
                target |= bit << i
    return f, target, tuple(response)


def check_b(n):
    data = B.parent / "history/R22/original/language/data" / f"canon{n}.bin"
    records = list(struct.iter_unpack("<BHHH", data.read_bytes()))
    mask = (1 << (1 << n)) - 1
    assert len(records) == mask + 1
    graph = {i: (a, b) for i, (depth, _, a, b) in enumerate(records) if depth}
    for t, (a, b) in graph.items():
        assert t == mask ^ (a & b)
        assert records[t][0] == max(records[a][0], records[b][0]) + 1

    @functools.cache
    def ancestors(t):
        if t not in graph:
            return set()
        a, b = graph[t]
        return ancestors(a) | ancestors(b) | {a, b}

    pending = set(itertools.product(range(n), essential(n - 1), essential(2)))
    counts = collections.Counter()
    out = {}
    for row in rows(PB / f"frozen/run01/tables/chains{n}.csv"):
        k = "xyzu".index(row["outer"])
        key = (k, int(row["F"]), int(row["G"]))
        pending.remove(key)
        f, t, wanted = compose(n, *key)
        assert f == int(row["lifted"]) and t == int(row["H"])
        assert row["byte_equal"] == "1"
        for value, label in ((t, "bits_H"), (f, "bits_F")):
            assert row[label] == format(value, "0" + str(1 << n) + "b")[::-1]
        pos, neg = f in ancestors(t), (mask ^ f) in ancestors(t)
        status = "original" if pos else "inverse_only" if neg else "absent"
        assert status == row["state"] and (row["strict"] == "accepted") == pos
        counts[status] += 1
        counts["both"] += int(pos and neg)
        out[key] = (f, t, pos, neg, wanted)
    assert not pending
    print("B", n, "inputs", len(out), "chains", len(out) * (1 << n), "rows", dict(counts))
    return graph, out


def align_a(triples):
    cases = []
    for row in rows(A / "cases.csv"):
        key = ("xyz".index(row["outer_port"]), int(row["F"]), int(row["G"]))
        f, t, pos, neg, wanted = triples.pop(key)
        assert (int(row["f"]), int(row["H"]), int(row["original"]), int(row["inverse_only"])) == (
            f, t, pos, neg and not pos)
        cases.append((int(row["case"]), key[0], f, t, wanted))
    assert not triples and len(cases) == len({(f, t) for _, _, f, t, _ in cases}) == 300
    print("A/B matched chains", len(cases))
    return cases


def read_table(path, left="a", right="b"):
    return {int(row["t"]): (int(row[left]), int(row[right])) for row in rows(path) if row[left]}


def score(name, table, cases, baseline, depths):
    """Cut the graph at f and find every path to an old input that avoids f."""
    assert set(table) == set(range(256)) - set(inputs)
    levels = {v: 0 for v in inputs}
    while len(levels) < 256:
        size = len(levels)
        for t, (a, b) in table.items():
            assert t == 255 ^ (a & b)
            if a in levels and b in levels:
                levels[t] = 1 + max(levels[a], levels[b])
        assert len(levels) > size, "cycle"
    changed = {t: v for t, v in levels.items() if depths[t] != v}
    if name in ("preserve", "maximize"):
        assert changed == {248: 4, 167: 4, 199: 4}
    else:
        assert not changed
    structural, effective, exact, isolated = set(), set(), set(), set()
    paths = []
    for case, slot, f, t, wanted in cases:
        @functools.cache
        def calculate(v, test):
            if v == f:
                return test
            if v in inputs:
                return v
            a, b = table[v]
            return 255 ^ (calculate(a, test) & calculate(b, test))

        pair = (f, t)
        response = (calculate(t, 0), calculate(t, 255))
        if response[0] != response[1]:
            effective.add(pair)
        stack, bypass = [[t]], []
        while stack:
            path = stack.pop()
            v = path[-1]
            if v == f:
                structural.add(pair)
            elif v in inputs:
                if v != inputs[slot]:
                    bypass.append(path)
            else:
                stack.extend(path + [u] for u in table[v])
        if response == wanted:
            exact.add(pair)
            if not bypass:
                isolated.add(pair)
            else:
                paths.append((case, f, t, min(bypass, key=len)))
    assert isolated <= exact <= effective <= structural
    print(name, "edits", sum(baseline[i] != j for i, j in table.items()), "new depths", changed,
          "structural / effective / distinct H / exact / exact & no bypass",
          len(structural), len(effective), len({t for _, t in effective}), len(exact), len(isolated))
    return effective, exact, isolated, paths


def check_upper(cases):
    """Recheck the five shared-node certificates from A's blindopt notes."""
    targets = collections.defaultdict(set)
    for _, _, f, t, _ in cases:
        targets[t].add(f)
    depths = dict.fromkeys(inputs, 0)
    while len(depths) < 256:
        new = {255 ^ (a & b) for a, b in itertools.combinations_with_replacement(depths, 2)} - depths.keys()
        assert new
        depths.update(dict.fromkeys(new, max(depths.values()) + 1))
    parents = collections.defaultdict(list)
    for a, b in itertools.combinations_with_replacement(range(256), 2):
        t = 255 ^ (a & b)
        if depths[t] == max(depths[a], depths[b]) + 1:
            parents[t].append((a, b))
    print("valid pairs", sum(map(len, parents.values())))
    print("forced 248 users", sorted(t for t in parents if all(248 in pair for pair in parents[t])))

    def capacity(t, goal):
        @functools.cache
        def options(i):
            tag = 1 << i if i in goal else 0
            if not parents[i]:
                return {tag}
            out = set()
            for a, b in parents[i]:
                if a == b:
                    out.update(v | tag for v in options(a))
                else:
                    out.update(v | w | tag for v in options(a) for w in options(b))
            return out
        return max(v.bit_count() for v in options(t))

    limits = {t: capacity(t, fs) for t, fs in targets.items()}
    cuts = [(127, [149,147,135], [192,160,136]), (254, [169,201,225], [3,5,17]),
            (253, [86,198,210], [3,10,34]), (251, [166,54,180], [12,5,68]),
            (239, [154,156,30], [48,80,17])]
    used = set()
    loss = 0
    for v, hs, fs in cuts:
        @functools.cache
        def reach(t):
            if t == v:
                return {v}
            return {t}.union(*(reach(a) | reach(b) for a, b in parents[t]))

        for t, f in zip(hs, fs):
            assert t not in used and f in targets[t] and f not in reach(t)
            assert limits[t] == len(targets[t]) == 2
            used.add(t)
        loss += len(fs) - capacity(v, set(fs))
    upper = sum(limits.values()) - loss
    print("upper =", sum(limits.values()), "-", loss, "=", upper)
    return depths, upper


inputs = [170, 204, 240]
manifests()
original, triples = check_b(3)
check_b(4)
cases = align_a(triples)
recommended = read_table(A / "retain-table.csv")
tables = {"original": original, "recommended": recommended,
          "blindopt": read_table(PA / "blind/tables.csv", "a1", "b1"),
          "blindbound": read_table(PA / "blind/tables.csv", "a2", "b2"),
          "preserve": read_table(PA / "retention/preserve.csv"),
          "maximize": read_table(PA / "retention/maximize.csv")}
depths, upper = check_upper(cases)
scores = {name: score(name, table, cases, recommended, depths) for name, table in tables.items()}
old, current = scores["original"], scores["recommended"]
assert all(len(scores[key][0]) == upper for key in ("recommended", "blindopt", "blindbound"))
assert old[0] <= current[0]
for name in ("preserve", "maximize"):
    assert {(119, 248), (136, 248)} <= scores[name][2]
    print(name, "previous hits retained", len(current[0] & scores[name][0]))
print("exact without bypass lost from original", sorted(old[2] - current[2]))
print("exact without bypass newly gained", len(current[2] - old[2]))
print("recommended: exact but bypassed (case, f, H, one path)")
for example in current[3]:
    print(example)
