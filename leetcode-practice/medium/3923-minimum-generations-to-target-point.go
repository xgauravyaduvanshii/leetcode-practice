// LeetCode 3923. Minimum Generations to Target Point — Medium
// https://leetcode.com/problems/minimum-generations-to-target-point/
// Submission 2208904057 — Accepted, Go (949/949 testcases)
//
// My thinking: same idea as the Python version — I simulate the
// generations one at a time. A pair of points that were both
// available before the previous generation was already combined when
// that generation was formed, so each new generation only needs
// pairs that involve at least one point from the previous generation
// — I pair every point of the last generation with every point
// known so far and keep the new floor midpoints. The first
// generation that contains the target is the answer, and if a
// generation adds no new point the target can never appear.
// Coordinates stay inside 0..6, so there are at most 343 distinct
// points and the simulation always terminates.
func minGenerations(points [][]int, target []int) int {
	type point struct{ x, y, z int }
	mid := func(a, b point) point {
		return point{(a.x + b.x) / 2, (a.y + b.y) / 2, (a.z + b.z) / 2}
	}
	tgt := point{target[0], target[1], target[2]}
	known := make(map[point]bool)
	for _, p := range points {
		known[point{p[0], p[1], p[2]}] = true
	}
	if known[tgt] {
		return 0
	}
	frontier := make(map[point]bool)
	for p := range known {
		frontier[p] = true
	}
	gen := 0
	for len(frontier) > 0 {
		gen++
		newPoints := make(map[point]bool)
		for a := range frontier {
			for b := range known {
				if a == b {
					continue
				}
				c := mid(a, b)
				if !known[c] {
					newPoints[c] = true
				}
			}
		}
		if newPoints[tgt] {
			return gen
		}
		for p := range newPoints {
			known[p] = true
		}
		frontier = newPoints
	}
	return -1
}
