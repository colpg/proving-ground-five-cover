import FiveCover
-- All six pairs on four points, as masks. Removing any one leaves a pair uncovered.
example : FiveCover.allCovered 4 2 [3,5,6,9,10,12] = true := by decide
example : FiveCover.allCovered 4 2 [3,5,6,9,10] = false := by decide
-- Covering every point is not the same as covering every pair.
example : FiveCover.allCovered 4 2 [3,12] = false := by decide
example : FiveCover.allCovered 4 5 [] = true := by decide
example : FiveCover.allCovered 0 0 [] = false := by decide
example : FiveCover.allCovered 0 0 [0] = true := by decide
example : FiveCover.allCovered 16 5 (List.replicate 113 255) = false := by decide
example : FiveCover.weight 16 65280 = 8 := by decide
example : (decide (65791 < 65536) && (FiveCover.weight 16 65791 == 8)) = false := by decide
