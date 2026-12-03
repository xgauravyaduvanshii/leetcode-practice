// LeetCode 3904. Smallest Stable Index II — Medium
// https://leetcode.com/problems/smallest-stable-index-ii/
// Submission 2208888706 — Accepted, Go (928/928 testcases)
//
// My thinking: same idea as the Python version — the instability
// score at index i is the largest value seen so far minus the
// smallest value still to come, so I walk the array once from the
// right to record the suffix minimum at every position, then walk
// it once from the left keeping the prefix maximum. The first index
// where prefix maximum minus suffix minimum is at most k is the
// smallest stable index, and if no index qualifies the answer is
// -1. Two linear passes, O(n) time.
func firstStableIndex(nums []int, k int) int {
	n := len(nums)
	suffMin := make([]int, n)
	cur := nums[n-1]
	for i := n - 1; i >= 0; i-- {
		if nums[i] < cur {
			cur = nums[i]
		}
		suffMin[i] = cur
	}
	prefMax := nums[0]
	for i, x := range nums {
		if x > prefMax {
			prefMax = x
		}
		if prefMax-suffMin[i] <= k {
			return i
		}
	}
	return -1
}
