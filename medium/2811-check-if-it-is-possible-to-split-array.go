// LeetCode 2811. Check if it is Possible to Split Array — Medium
// https://leetcode.com/problems/check-if-it-is-possible-to-split-array/
// Submission 2205310824 — Accepted, Go
//
// My thinking: same idea as the Python version — length 1 or
// 2 always splits; otherwise some adjacent pair must sum to
// at least m, so it can be peeled off as a good piece.
func canSplitArray(nums []int, m int) bool {
    if len(nums) <= 2 {
        return true
    }
    for i := 0; i+1 < len(nums); i++ {
        if nums[i]+nums[i+1] >= m {
            return true
        }
    }
    return false
}
