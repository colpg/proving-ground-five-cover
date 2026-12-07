"""Bounded unrestricted CPU pilot for C(16,8,5). No solver library or network.
python3 tools/repair.py public-114.txt --steps 3000 --seed 7
Only print a purported solution after independent verification by check_cover.audit.
"""
import argparse
from itertools import combinations
from pathlib import Path
from random import Random
from check_cover import audit

def bits(xs):
    return sum(1 << i for i in xs)

def run(filename, steps, seed):
    rng = Random(seed)
    source = [tuple(int(i) for i in s.split()) for s in filename.read_text().splitlines() if s.strip()]
    audit(source,114)
    seeds = [bits(i-1 for i in row) for row in source]
    if len(set(seeds)) != 114:
        raise ValueError("expected the 114 distinct blocks of a starting design")
    req = {bits(q):i for i,q in enumerate(combinations(range(16),5))}
    blocks = {}
    choices = [[] for _ in req]
    for row in combinations(range(16),8):
        b = bits(row)
        blocks[b] = tuple(req[bits(q)] for q in combinations(row,5))
        for q in blocks[b]: choices[q].append(b)
    selected, count, missing = set(seeds), [0]*len(req), set()
    for b in selected:
        for q in blocks[b]: count[q]+=1
    def drop(b):
        selected.remove(b)
        for q in blocks[b]:
            count[q]-=1
            if count[q]==0: missing.add(q)
    def add(b):
        selected.add(b)
        for q in blocks[b]:
            count[q]+=1
            missing.discard(q)
    def loss(b):
        return sum(count[q]==1 for q in blocks[b])
    drop(min(sorted(selected),key=loss))
    best, since = len(missing),0
    print(f"start: 113 blocks, {best} uncovered",flush=True)
    for step in range(1,steps+1):
        if not missing:break
        # Fix a random hole; every legal block covering it is eligible. Retain
        # random ties; no translation symmetry or predefined orbit is imposed.
        hole = rng.choice(sorted(missing))
        sample = rng.sample(choices[hole],40)
        entering = max(sample,key=lambda b:sum(count[q]==0 for q in blocks[b]))
        add(entering)
        others = sorted(selected-{entering})
        leaving = rng.choice(others) if since>0 and since%60 in (0,1,2,3) else min(rng.sample(others,55),key=loss)
        drop(leaving)
        if len(missing)<best:
            best,since = len(missing),0
            print(f"step {step}: {best} uncovered",flush=True)
        else: since+=1
    if not missing:
        rows = [[i+1 for i in range(16) if b >> i & 1] for b in sorted(selected)]
        audit(rows,113)
        for row in rows: print(*row)
    else:
        print(f"No witness in {steps} steps; best {best} uncovered. Not a lower bound.")
if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file",type=Path);p.add_argument("--steps",type=int,default=3000);p.add_argument("--seed",type=int,default=7)
    ns=p.parse_args();run(ns.file,ns.steps,ns.seed)
