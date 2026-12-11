# An improving covering has no symmetry of order 11 or 13

An 11-cycle forces at least **121 blocks**; a 13-cycle forces at least **117**. Thus the automorphism group of any covering with at most 113 blocks has order divisible by neither 11 nor 13 (Cauchy's theorem). These are restrictions on the symmetry of a solution, **not** an improvement of the unrestricted lower bound of 104. Neither proof assumes that the solution resembles the known 114-block schedule.

Let the degree of a point or pair be the number of chosen blocks containing it. A point has degree at least 52; a pair at least 24. Indeed, its link (delete the point or pair from all incident blocks) is a covering with parameters (15,7,4) or (14,6,3). Starting from the [exact covering number C(13,5,2) = 10](https://ljcr.dmgordon.org/cover/show_cover.php?k=5&t=2&v=13), point counting gives ceilings 24, 52, and finally 104 for (16,8,5). [The three numerical steps](https://theoremdb.org/records/cd1685-claim-lower-104/) are also recorded separately.

### An 11-cycle

There are five fixed points. No eight-set is fixed: it can neither contain the entire cycle nor be made from only fixed points. The block count, each fixed point's degree, and each fixed pair's degree are consequently multiples of 11. A fixed pair therefore occurs at least 33 times. For a fixed point, sum its pair degrees over the fifteen other points. This gives seven times its degree, at least `4 × 33 + 11 × 24 = 396`. Its degree is thus at least 66, the first multiple of 11 meeting the inequality. The total point degrees are at least `5 × 66 + 11 × 52 = 902`. With 110 blocks there are only `8 × 110 = 880` point incidences. The next permissible block count is 121.

### A 13-cycle

There are three fixed points and again no fixed eight-set. Between 104 and 116 inclusive the only permissible block count is 104: eight orbits of thirteen blocks. Since `104 × 8 = 16 × 52`, every point has degree exactly 52. At a fixed point the sum of its pair degrees is `7 × 52 = 364`. The two other fixed points contribute at least 26 each (multiples of 13), and the moving points at least 24 each; `2 × 26 + 13 × 24 = 364`. Consequently each pair of fixed points belongs to exactly **two** block orbits, and each fixed point belongs to **four**.

Call a translation orbit of subsets of the thirteen moving points a *necklace*. There are six pair, 22 triple, and 55 four-set necklaces: divide the respective binomial coefficient by 13, since no proper nonempty subset is fixed by a nontrivial translation.

At least one block orbit must contain all three fixed points. If two do, these are all the orbits through any fixed pair. Each has five moving points, so together they cover at most `2 × C(5,3) = 20` of the required 22 moving-triple necklaces through that pair. Thus exactly one orbit contains all three fixed points; write **A** for its moving five-set necklace. For each of the three fixed pairs there is exactly one *pair-only* block orbit, with moving six-set necklace **B**. Through each fixed point there is then one further *singleton-only* orbit, with moving seven-set necklace **X**.

The remaining calculation is small and uses only necessary conditions:

1. A must cover every moving-pair necklace (extend the three fixed points to a five-set).
2. Each pair-only B, together with A, must cover every moving-triple necklace.
3. For any one fixed point, A, its two incident pair-only necklaces, and its singleton-only X must cover every moving-four-set necklace.

The [standard-library checker](large_prime_cycles.py) enumerates all 99 five-set, 132 six-set and 132 seven-set necklaces. Of the 63 choices of A that pass the first test, 39 admit no B and 24 admit exactly one. Even allowing every X, the greatest coverage in the third test is **44 out of 55**. This excludes 104; the next permissible block count is 117. No 117-block construction is asserted.

Run `python3 research/large_prime_cycles.py` from the repository root. The calculation uses no SAT solver, no sampled cases and no copy of the 114-block design.
