// LeetCode 2857. Count Pairs of Points With Distance k — Medium
// https://leetcode.com/problems/count-pairs-of-points-with-distance-k/
// Submission 2205451379 — Accepted, Go
//
// My thinking: same idea as the Python version — for a pair the
// xor distances must add up to k, so for a new point (x, y) the
// earlier point it pairs with is (x xor a, y xor (k - a)) for
// some split a from 0 to k. I count matching earlier points in
// a map, then record this point. Each pair is counted once,
// when its later point arrives.
func countPairs(coordinates [][]int, k int) int {
	seen := make(map[[2]int]int)
	ans := 0
	for _, p := range coordinates {
		x, y := p[0], p[1]
		for a := 0; a <= k; a++ {
			ans += seen[[2]int{x ^ a, y ^ (k - a)}]
		}
		seen[[2]int{x, y}]++
	}
	return ans
}
