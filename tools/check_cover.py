"""Verify a plain 1-based block list; optionally audit the local neighborhood.

python3 tools/check_cover.py 16.8.5.txt [--budget 113] [--private]
No search restriction (including symmetry) is part of the verification.
"""
import argparse
import itertools
from collections import Counter
from pathlib import Path

def audit(rows, budget, private=False):
    blocks = []
    for row in rows:
        b = frozenset(row)
        if len(row) != 8 or len(b) != 8 or not b <= set(range(1,17)):
            raise ValueError("each row must have eight distinct points in 1..16")
        blocks.append(b)
    if len(blocks) > budget:
        raise ValueError(f"{len(blocks)} rows exceed budget {budget}")
    five = list(map(frozenset,itertools.combinations(range(1,17),5)))
    owners = [[i for i,b in enumerate(blocks) if q <= b] for q in five]
    counts = Counter(map(len,owners))
    if counts[0]:
        raise ValueError(f"{counts[0]} uncovered five-sets; first: {sorted(five[next(i for i,o in enumerate(owners) if not o)])}")
    print(f"{len(blocks)} rows, {len(five)} five-sets; coverage multiplicities {dict(sorted(counts.items()))}")
    if private:
        private5 = [[q for q,o in zip(five,owners) if o==[i]] for i in range(len(blocks))]
        print("private five-sets per block:",dict(sorted(Counter(map(len,private5)).items())))
        histogram = Counter()
        for b, ps in zip(blocks,private5):
            # A replacement block other than b misses a point of b. If d
            # replacement blocks are enough, their d omitted points (allowing
            # repeats) cannot be contained in any private five-set of b.
            smallest = next(k for k in range(9) if any(not any(set(s)<=q for q in ps)
                               for s in itertools.combinations(sorted(b),k)))
            histogram[smallest] += 1
        print("minimum distinct omitted points not in any private five-set:",dict(sorted(histogram.items())))
if __name__ == "__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file",type=Path)
    ap.add_argument("--budget",type=int,default=114)
    ap.add_argument("--private",action="store_true")
    ns=ap.parse_args()
    try:
        audit([list(map(int,row.split())) for row in ns.file.read_text().splitlines() if row.strip()],ns.budget,ns.private)
    except ValueError as e:
        ap.exit(1,str(e)+"\n")
