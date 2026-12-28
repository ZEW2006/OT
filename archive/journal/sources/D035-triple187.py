"""Q12 的一个同深子族。请在三线移交包根目录运行 python -B triple187.py。

只读 Python 3.10+ 标准库脚本。独立解码既存 zeta.bin，不重建五元深度。
输入为五元功能编号，行号从零起。选择三个不同严格替身，检验其名单
是否恰好还原一个原点。此问题与用一个共用点接手三个原点有别。
"""
import csv
import hashlib
import itertools
import json
from collections import Counter
from functools import lru_cache
from math import comb
from pathlib import Path

DATA = Path("history/R22/original/language/data")
FULL = (1 << 32) - 1
BASE = 4294967014
ZEROS = FULL ^ BASE
LOW = [r for r in range(32) if r.bit_count() <= 2]
HIGH = [31 - r for r in LOW]
SIZE = 1 << 16


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def read_csv(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def subsets(mask):
    s = mask
    while s:
        yield s
        s = (s - 1) & mask
    yield 0


def unpack(x, positions):
    return sum(1 << pos for i, pos in enumerate(positions) if (x >> i) & 1)


def pack(x, positions):
    return sum(1 << i for i, pos in enumerate(positions) if (x >> pos) & 1)


def permutations():
    for p in itertools.permutations(range(5)):
        yield tuple(LOW.index(unpack(r, p)) for r in LOW)


def depth_and_goals():
    # 每个块对应高半行在输入置换下的最小代表。块内低半行遍历 0..65535。
    # 字节值等于深度加一。每个高半行只用其遇到的第一个置换。
    raw = (DATA / "zeta.bin").read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    require(digest == "fbc5e4c510a7abf224855c1e8fffa580133ecd83691e29447e195f38b095185e",
            "Unexpected zeta.bin digest: " + digest)
    moves = list(permutations())
    index = {}
    blocks = 0
    goals = set()
    # 用一个字节的最低位表示一条记录，按块筛出全部深度 7 的目标。
    # 只保留在原点的四个零行上全为 1 的目标。其余目标不能由原点
    # 或进一步清零所得的替身生成。四个零行都在 LOW 中。
    low_zeros = pack(ZEROS, LOW)
    require(unpack(low_zeros, LOW) == ZEROS, "zero rows outside LOW")
    filters = {}
    depth7 = bytes(int(b == 8) for b in range(256))
    for representative in range(SIZE):
        if representative in index:
            continue
        base = blocks * SIZE
        blocks += 1
        eligible = int.from_bytes(raw[base:base + SIZE].translate(depth7), "little")
        for move in moves:
            high = unpack(representative, move)
            if high in index:
                continue
            index[high] = (base, move)
            need = pack(low_zeros, move)
            if need not in filters:
                filters[need] = int.from_bytes(
                    bytes(int(low & need == need) for low in range(SIZE)), "little")
            hits = filters[need] & eligible
            while hits:
                flag = hits & -hits
                hits -= flag
                low = unpack((flag.bit_length() - 1) // 8, move)
                goals.add(unpack(high, HIGH) | unpack(low, LOW))
    require(blocks == 1088 and len(index) == SIZE, "incomplete orbit index")

    @lru_cache(None)
    def depth(x):
        base, move = index[pack(x, HIGH)]
        return raw[base + pack(pack(x, LOW), move)] - 1

    require(all(depth(t) == 7 and t & ZEROS == ZEROS for t in goals), "goal decode")
    return depth, goals, digest


def main():
    depth, goals, digest = depth_and_goals()
    groups = [{5, 9, 17}, {6, 10, 18}, {17, 18, 20, 24}]
    forbidden = [sum(1 << r for r in group) for group in groups]
    domain = forbidden[0] | forbidden[1] | forbidden[2]
    G = [g for g in subsets(domain) if all(g & u != u for u in forbidden)]
    require(len(G) == 187 and all(depth(BASE ^ g) == 6 for g in G), "family depth")
    require(all(depth(BASE ^ g) == 7 for g in subsets(domain) if g not in G),
            "excluded masks")

    # d(c_g)=6。合格目标必须深度 7。在 c_g 输出 1 的行，q 被目标唯一确定，
    # 其余行可自由取值。检查 q 的深度后才计入搭档名单。
    partners = {}
    for g in G:
        zeros = ZEROS | g
        partners[g] = {(FULL ^ t) | r for t in goals if zeros & t == zeros
                       for r in subsets(zeros) if depth((FULL ^ t) | r) <= 6}
    old = read_csv("partners-281.csv")
    require({(FULL ^ (BASE & q), q) for q in partners[0]} ==
            {(int(row["t"]), int(row["q"])) for row in old}, "original partners")
    # 所有可接手的函数只可改变原名单从未观察到的行。原点在这些行全为 1。
    visible = 0
    for q in partners[0]:
        visible |= q
    require(FULL ^ visible == domain and BASE & domain == domain, "editable rows")
    require(len(goals) == 17 and len(partners[0]) == 136, "base counts")
    require({g: len(p) for g, p in partners.items()} ==
            {int(row["deleted"]): int(row["X"]) for row in read_csv("family.csv")},
            "family cardinalities")
    universe = sorted(set.union(*partners.values()))
    require(all(partners[0] < partners[g] for g in G if g), "not strict")
    require(all(FULL ^ ((BASE ^ g) & q) == FULL ^ (BASE & q)
                for g in G for q in partners[0]), "takeover changes output")
    pos = {q: i for i, q in enumerate(universe)}

    def encode(items):
        buf = bytearray((len(pos) + 7) // 8)
        for q in items:
            i = pos[q]
            buf[i >> 3] |= 1 << (i & 7)
        return int.from_bytes(buf, "little")

    B = {g: encode(p) for g, p in partners.items()}
    strict = [g for g in G if g]
    require(all(B[a] & B[b] == B[a & b]
                for a, b in itertools.combinations_with_replacement(G, 2)), "pair law")
    pair_hits = sum(B[a] & B[b] == B[0] for a, b in itertools.combinations(strict, 2))
    hits = total = 0
    for a, b, c in itertools.combinations(strict, 3):
        common = B[a] & B[b] & B[c]
        if common != B[a & b & c] or (common == B[0]) != (a & b & c == 0):
            raise ValueError(("triple mismatch", a, b, c))
        total += 1
        hits += common == B[0]

    # 另一条计算只用清零行的容斥。对每个 S，数三个改法均含 S 的无序组。
    terms = Counter()
    for s in subsets(domain):
        terms[s.bit_count()] += comb(sum(g & s == s for g in strict), 3)
    independent = sum((-1) ** k * n for k, n in terms.items())
    require(hits == independent, "inclusion-exclusion mismatch")
    require((len(universe), pair_hits, total, hits) == (45452, 2562, 1055240, 505391),
            "unexpected result")
    print(json.dumps(dict(base=BASE, zeta_sha256=digest, depth7_candidates=len(goals),
                          targets=len({FULL ^ (BASE & q) for q in partners[0]}),
                          editable_rows=domain.bit_count(), family=len(G), strict=len(strict),
                          base_partners=len(partners[0]), partner_union=len(universe),
                          pairs=comb(len(strict), 2), exact_pairs=pair_hits,
                          triples=total, exact_triples=hits, mismatches=0,
                          inclusion_exclusion=independent,
                          terms=[terms[i] for i in range(domain.bit_count() + 1)]),
                     indent=2))


if __name__ == "__main__":
    main()
