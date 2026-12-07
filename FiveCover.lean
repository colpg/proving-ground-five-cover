namespace FiveCover

/-- Number of set bits among positions 0 through n-1. -/
def weight : Nat → Nat → Nat
  | 0, _ => 0
  | n+1, b => b % 2 + weight n (b / 2)

/-- All k-subsets of the low n points must be covered. Blocks in bs have already
    survived the choices of higher points. At point n, check both choices:
    omit it with the same blocks, or include it and keep only blocks containing it.
    Choosing zero further points requires a surviving block; choosing too many is vacuous. -/
def allCovered : Nat → Nat → List Nat → Bool
  | _, 0, bs => !bs.isEmpty
  | 0, _+1, _ => true
  | n+1, k+1, bs =>
    if k > n then true else
    allCovered n (k+1) bs && allCovered n k (bs.filter fun b => b.testBit n)

/-- Blocks are 16-bit masks of weight eight. Multiplicity cannot help an upper bound. -/
def HasCover (budget : Nat) : Prop := ∃ bs : List Nat, bs.length ≤ budget ∧
  (bs.all fun b => decide (b < 65536) && (weight 16 b == 8)) = true ∧
  allCovered 16 5 bs = true

end FiveCover
