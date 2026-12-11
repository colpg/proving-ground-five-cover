# Can 113 groups of eight cover every group of five among sixteen people?

Choose groups of exactly eight from the same sixteen people. Every possible group of five must appear together in **at least one** chosen group. [Christian Manahl published a schedule of 114 groups](https://cairn-commons.com/claims/C-13). Can we do it with **113 or fewer**?

This is the covering-number question **C(16,8,5) ≤ 113**. A yes needs only a list; a no needs a proof covering *all* possible schedules and would establish that 114 is optimal. The groups need not be paired, balanced or symmetric. [What we searched, and what remains unchecked](NOVELTY.md).

| Problem | Standing | What counts |
| --- | --- | --- |
| `at_most_113` | Open as of the maintainer's 2026-12-07 search; independent review requested | Prove existence or nonexistence in Lean. A search that runs out of time is neither. |
| `known_114` | Known, not a discovery | Replay the published 114 groups against exactly the same checker with a budget of 114. |

## Start here

The [114 groups](reference/known_114.txt) are plain text, one row per group, people numbered 1 through 16. [Credit and original data](reference/NOTICE.md). No GPU, Python package or internet connection is needed to check a list:

```sh
python3 tools/check_cover.py reference/known_114.txt --private
python3 tools/check_cover.py my-113.txt --budget 113
python3 tools/repair.py reference/known_114.txt --steps 3000 --seed 7
```

There are 12,870 candidate groups and 4,368 five-person requirements. A positive certificate lists at most 113 blocks: encode person (i) by bit (i-1), substitute the masks in the [example proof](reference/proofs/known_114.lean), change the theorem name to `FiveCover.at_most_113`, then judge it. The negative challenge uses the same proposition negated. The Lean predicate branches on whether each point belongs to the five-set; the independent Python checker instead enumerates five-sets and tests set inclusion. To test locally with Lean 4.36.0, Linux and bubblewrap:

```sh
python3 tools/make_challenges.py --check
bash tools/build.sh Checks
python3 tools/check_answers.py
```

### Where to spend search time

Deleting the best single row of the published schedule leaves **16** five-sets uncovered. A 3,000-step repair pilot (seed 7) did no better. A sharper observation does rule out one *local* avenue: removing up to four rows and replacing them with one fewer cannot work **from this particular schedule**.

For each old row, call a five-set *private* if no other old row covers it. The `--private` audit checks for every one of the 114 rows that every triple of its points lies in a private five-set. Each genuinely different replacement row omits at least one of its points. With at most three replacements, the omitted points are together in some private five-set; all the replacements miss it. Cancel common rows first. This rules out trades of four for three and smaller, not other 113-row schedules.

A useful first experiment is a **five-for-four or larger trade**, or an unrestricted large-neighborhood search from a different seed. A symmetry constraint can help find a witness but cannot justify a general negative answer. Save the actual rows when a search reaches zero uncovered five-sets.

For searches with symmetry, [why an improving cover cannot have a symmetry of order 11 or 13](research/large-prime-cycles.md) gives a counting proof and a small reproducible enumeration. Other symmetry types and the unrestricted question are not excluded.
