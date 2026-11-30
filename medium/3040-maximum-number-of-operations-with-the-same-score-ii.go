// LeetCode 3040. Maximum Number of Operations With the Same Score II — Medium
// https://leetcode.com/problems/maximum-number-of-operations-with-the-same-score-ii/
// Submission 2206393843 — Accepted, Go
//
// My thinking: same idea as the Python version — the first operation
// fixes the score (only three candidates), and for a fixed score the
// answer on an interval is a memoised recursion over exactly three
// moves: delete the first two, the last two, or the first and last,
// each only when its sum is the score. There is no skip move, since
// deletions only ever touch the current ends.
func maxOperations(nums []int) int {
	n := len(nums)
	best := 0
	seen := map[int]bool{}
	for _, s := range []int{nums[0] + nums[1], nums[0] + nums[n-1], nums[n-1] + nums[n-2]} {
		if seen[s] {
			continue
		}
		seen[s] = true
		memo := make([][]int, n)
		for i := range memo {
			memo[i] = make([]int, n)
			for j := range memo[i] {
				memo[i][j] = -1
			}
		}
		var f func(l, r int) int
		f = func(l, r int) int {
			if l >= r {
				return 0
			}
			if memo[l][r] != -1 {
				return memo[l][r]
			}
			res := 0
			if nums[l]+nums[l+1] == s {
				if v := 1 + f(l+2, r); v > res {
					res = v
				}
			}
			if nums[r-1]+nums[r] == s {
				if v := 1 + f(l, r-2); v > res {
					res = v
				}
			}
			if nums[l]+nums[r] == s {
				if v := 1 + f(l+1, r-1); v > res {
					res = v
				}
			}
			memo[l][r] = res
			return res
		}
		if v := f(0, n-1); v > best {
			best = v
		}
	}
	return best
}
