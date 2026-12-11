"""Check the finite part of the 13-cycle obstruction. Python standard library only.

Represent the thirteen moved points by Z/13. A necklace is one translation
orbit of a subset; this script uses tuples rather than group/SAT software.
See large-prime-cycles.md for the reductions (including the 11-cycle proof).
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import comb


def necklace(points):
    return min(tuple(sorted((x - pivot) % 13 for x in points)) for pivot in points)


def necklaces(size):
    reps = {necklace(q) for q in combinations(range(13), size)}
    assert 13 * len(reps) == comb(13, size)
    return sorted(reps)


def covers(block, size):
    return {necklace(s) for s in combinations(block, size)}


def main():
    all_pairs, all_triples, all_fours = (set(necklaces(i)) for i in (2, 3, 4))
    fives, sixes, sevens = (necklaces(i) for i in (5, 6, 7))
    triple = {b: covers(b, 3) for b in fives + sixes}
    four = {b: covers(b, 4) for b in fives + sixes + sevens}

    eligible = [a for a in fives if covers(a, 2) == all_pairs]
    multiplicities = Counter()
    best = None
    for a in eligible:
        choices = [b for b in sixes if triple[a] | triple[b] == all_triples]
        multiplicities[len(choices)] += 1
        # Each fixed point belongs to two pair-only blocks, so allow their
        # necklaces to be different, or the same. Relative shifts do not
        # matter: a chosen block brings every translate with it.
        for b, c in combinations_with_replacement(choices, 2):
            fixed_part = four[a] | four[b] | four[c]
            score = max(len(fixed_part | four[x]) for x in sevens)
            best = score if best is None else max(best, score)

    assert (len(all_pairs), len(all_triples), len(all_fours)) == (6, 22, 55)
    assert (len(fives), len(sixes), len(sevens)) == (99, 132, 132)
    assert (len(eligible), dict(multiplicities), best) == (63, {0: 39, 1: 24}, 44)
    print(f"Normal 5-set necklaces: {len(fives)}; cover all six pairs: {len(eligible)}.")
    print("Compatible 6-set necklaces: none for 39; exactly one for 24.")
    print(f"Best 4-set coverage for a fixed point: {best} of {len(all_fours)}.")
    print("No 104-block cover with a 13-cycle (under the cited link lower bounds).")


if __name__ == "__main__":
    main()
