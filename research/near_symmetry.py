"""Replay the near-invariant C(16,8,5) obstruction; Python 3.10+, stdlib only."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
GENERATORS = (
    (15,14,13,12,10,11,8,9,6,7,4,5,3,2,1,0),
    (11,10,9,8,14,15,12,13,3,2,1,0,7,6,5,4),
    (5,4,7,6,1,0,3,2,14,15,12,13,11,10,9,8),
    (13,12,15,14,8,9,10,11,7,6,5,4,3,2,1,0),
)


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def encode(points):
    return sum(1 << p for p in points)


def group():
    identity = tuple(range(16))
    assert all(sorted(g) == list(identity) for g in GENERATORS)
    seen, todo = {identity}, [identity]
    while todo:
        p = todo.pop()
        for g in GENERATORS:
            q = tuple(g[i] for i in p)
            if q not in seen:
                seen.add(q)
                todo.append(q)
    assert len(seen) == 256
    return seen


def image(mask, perm):
    return encode(perm[i] for i in bits(mask))


def orbits(k, permutations):
    unseen = {encode(s) for s in combinations(range(16), k)}
    owner = {}
    while unseen:
        rep = min(unseen)
        orbit = {image(rep, g) for g in permutations}
        assert orbit <= unseen
        unseen -= orbit
        owner.update(dict.fromkeys(orbit, rep))
    return owner


def affordable(requirements, costs, budget):
    """Can a subset of columns hit all requirements within the budget?"""
    # If A is contained in B as sets of alternatives, hitting A also hits B.
    minimal = []
    for c in sorted(set(requirements), key=lambda x: (x.bit_count(), x)):
        if not any(c & d == d for d in minimal):
            minimal.append(c)
    covers = [encode(j for j, c in enumerate(minimal) if c >> i & 1)
              for i in range(len(costs))]
    cheap = [encode(i for i, c in enumerate(costs) if c <= b)
             for b in range(budget + 1)]
    nodes = 0

    @lru_cache(maxsize=100_000)
    def visit(b, missing, available):
        nonlocal nodes
        nodes += 1
        if not missing:
            return True
        available &= cheap[b]
        choices = []
        for j in bits(missing):
            opt = minimal[j] & available
            if not opt:
                return False
            if opt & (opt - 1) == 0:
                i = opt.bit_length() - 1
                return visit(b - costs[i], missing & ~covers[i], available ^ opt)
            choices.append((opt.bit_count(), opt))
        # Pairwise-disjoint sets of alternatives cannot share a paying column.
        used = needed = 0
        choices.sort()
        for _, opt in choices:
            if not used & opt:
                used |= opt
                needed += min(costs[i] for i in bits(opt))
                if needed > b:
                    return False
        for i in bits(choices[0][1]):
            available ^= 1 << i
            if visit(b - costs[i], missing & ~covers[i], available):
                return True
        return False

    answer = visit(budget, (1 << len(minimal)) - 1, (1 << len(costs)) - 1)
    visit.cache_clear()
    return answer, nodes


def main():
    if not __debug__:
        raise SystemExit("Verification requires assertions: do not run Python with -O.")
    g = group()
    block, quint = orbits(8, g), orbits(5, g)
    costs, masses = Counter(block.values()), Counter(quint.values())
    assert sum(costs.values()) == 12870 and sum(masses.values()) == 4368
    assert all(cost % 2 == 0 for cost in costs.values())
    ref = HERE.parent / "reference" / "known_114.txt"
    seed = {encode(int(x) - 1 for x in line.split())
            for line in ref.read_text().splitlines() if line.strip()}
    assert len(seed) == 114 and seed <= block.keys()
    assert all(image(b, p) in seed for b in seed for p in GENERATORS)
    assert all(any((b & q) == q for b in seed) for q in quint)
    # One ordinary block's multiplicities across quintet orbits are constant
    # throughout its block orbit, because permutations preserve inclusion.
    stats = {b: Counter(quint[encode(q)] for q in combinations(bits(b), 5))
             for b in costs}
    cuts = json.loads((HERE / "near_symmetry_prices.json").read_text())
    extra = json.loads((HERE / "near_symmetry_extension.json").read_text())
    from residual_search import decide
    # Three edges of a triangle require three 2-sets, not two.
    assert decide([3, 5, 6], 3, points=3, block_size=2, strength=2)[0]
    assert not decide([3, 5, 6], 2, points=3, block_size=2, strength=2)[0]
    assert affordable([0b011, 0b110], [3, 5, 3], 5)[0]
    assert not affordable([0b011, 0b110], [3, 5, 3], 4)[0]
    for e in range(1, 22, 2):
        cap = 113 - e
        candidates = sorted(b for b in costs if costs[b] <= cap)
        inc = {q: encode(i for i, b in enumerate(candidates) if stats[b][q])
               for q in masses}
        needs = [inc[q] for q, n in masses.items()
                 if n > e * max(row[q] for row in stats.values())]
        record = extra.get(str(e), {})
        for support in (cuts[str(e)] if not record else record["prices"]):
            weights = dict(support)
            assert len(weights) == len(support) and weights
            assert all(q in masses and type(w) is int and w > 0 for q,w in support)
            total = sum(masses[q] * w for q,w in support)
            one = max(sum(row[q] * w for q,w in support) for row in stats.values())
            assert total > e * one, (e, support)
            options = 0
            for q in weights:
                options |= inc[q]
            needs.append(options)
        # If a family of ordinary requirements cannot be covered by e arbitrary
        # blocks, at least one of its requirements must be covered by the core.
        types = []
        for mask_list in record.get("types", []):
            assert mask_list and all(q in masses for q in mask_list)
            target = [q for q, rep in quint.items() if rep in mask_list]
            answer, nodes = decide(target, e)
            assert not answer, ("exception cover found", e, mask_list)
            types.append(target)
            print(f"  residual of {len(target)} five-sets excluded ({nodes} nodes)", flush=True)
        for index, perm in record.get("instances", []):
            assert sorted(perm) == list(range(16))
            reps = {quint[image(q, perm)] for q in types[index]}
            options = 0
            for q in reps:
                options |= inc[q]
            needs.append(options)
        answer, nodes = affordable(needs, [costs[b] for b in candidates], cap)
        assert not answer, ("core not excluded", e)
        print(f"exceptions {e-1:2d} or {e:2d}: excluded ({nodes} search nodes)", flush=True)


if __name__ == "__main__":
    main()
