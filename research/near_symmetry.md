# How far can a 113-block cover retain the reference symmetry?

Fix the degree-16 permutation group `G` generated in
[near_symmetry.py](near_symmetry.py). It has 256 elements, each preserving
[the 114-block reference family](../reference/known_114.txt). Every
`C(16,8,5)` cover with **at most 113** blocks must have **at least 16**
blocks outside its largest `G`-invariant subfamily. (The same holds after
simultaneously relabelling the points and the group.) This is not a lower
bound of 114 for the unrestricted covering number. Nor does it rule out a
different symmetry group or show that 16 exceptions suffice.

## Short replay

From any working directory, run `python3 /path/to/research/near_symmetry.py`
(Python 3.10+, standard library, no solver or network). Expected output:
eight lines excluding `0 or 1`, ..., `14 or 15`. No external solver is
trusted; the checker regenerates the incidence system and tests all supplied
integer inequalities before doing its own search.

## Why the check works

1. A core invariant under `G` is a union of complete orbits of 8-sets
   (blocks). Choosing a block orbit costs its size. Each orbit of 5-sets
   (requirements) is completely covered by a chosen block orbit, or not
   covered at all. A representative block suffices to decide which.
2. Suppose there are exactly `e` blocks outside such a core. For a nonempty
   family of requirement orbits, assign each ordinary 5-set in orbit `Q`
   a nonnegative integer price `w_Q`. If no core block meets these
   requirements, the exceptions must cover their total price
   `T = sum |Q| w_Q`. Compute `M`, the maximum sum of prices in a single
   ordinary block. If `T > e M`, the core must cover at least one of
   those orbits. This remains valid when uncovered 5-sets overlap in blocks.
3. Prices in [the certificate](near_symmetry_prices.json) only propose such
   inequalities. The checker recomputes `T` and `M` by enumeration, also
   including every valid one-orbit, unit-price inequality. It then tests
   whether any union of block orbits of cost at most `113-e` can meet all
   these necessary conditions. It cannot, for each odd `e` from 1 to 15.
   The search branches on all alternatives for a still-unsatisfied
   requirement; disjoint option sets provide a lower bound on remaining cost.
4. Every block orbit has even cardinality (checked). For odd `e`, the
   largest affordable **even** core size is identical for `e-1` and `e`.
   A price inequality valid with `e` exceptions remains valid with fewer.
   Thus the same eight checks also exclude every even count from 0 to 14.

The certificate names an orbit by the least integer bitmask in it, with
point 1 the low bit. The verification includes the 114-block positive
control and small positive/negative controls for the weighted search.
