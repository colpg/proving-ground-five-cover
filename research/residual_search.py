"""Unit-cost exact cover of named five-sets by ordinary eight-sets (standard library)."""
from itertools import combinations


def positions(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def decide(holes, exceptions, points=16, block_size=8, strength=5):
    """Return (cover exists, search nodes). Negative results are exhaustive."""
    index = {q: i for i, q in enumerate(holes)}
    hitting = [set() for _ in holes]
    patterns = set()
    for block in combinations(range(points), block_size):
        covered = 0
        for sub in combinations(block, strength):
            i = index.get(sum(1 << p for p in sub))
            if i is not None:
                covered |= 1 << i
        if covered:
            patterns.add(covered)
    maximal = []
    for col in sorted(patterns, key=lambda x: (-x.bit_count(), x)):
        rare = min(positions(col), key=lambda j: len(hitting[j]))
        # A superset covers everything this row does, at the same cost.
        if any(col & other == col for other in hitting[rare]):
            continue
        maximal.append(col)
        for j in positions(col):
            hitting[j].add(col)
    nodes = 0

    def visit(missing, columns, left):
        nonlocal nodes
        nodes += 1
        if not missing:
            return True
        if not left:
            return False
        n = missing.bit_count()
        gains = {col: (missing & col).bit_count() for col in columns}
        top = sorted(gains.values(), reverse=True)[:left]
        if sum(top) < n:
            return False
        # A column disjoint from too many holes cannot be in a solution: even the
        # best other left-1 columns wouldn't make up the shortfall.
        least = max(1, n - sum(top[:left - 1]))
        live = {c: v for c, v in gains.items() if v >= least}
        # At least one selected column gains the average, or more. Alternatively,
        # every selected cover must contain a column hitting any given hole.
        branch = [c for c, v in live.items() if v * left >= n]
        for j in sorted(positions(missing), key=lambda t: len(hitting[t]))[:12]:
            options = [c for c in hitting[j] if c in live]
            if len(options) < len(branch):
                branch = options
            if not branch:
                return False
        for c in sorted(branch, key=lambda b: (-live[b], b)):
            # Earlier siblings already handled solutions including an earlier column.
            del live[c]
            if visit(missing & ~c, live, left - 1):
                return True
        return False

    result = visit((1 << len(index)) - 1, maximal, exceptions)
    return result, nodes
