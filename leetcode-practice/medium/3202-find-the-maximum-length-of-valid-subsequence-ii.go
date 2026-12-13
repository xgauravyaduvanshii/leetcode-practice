// LeetCode 3202. Find the Maximum Length of Valid Subsequence II — Medium
// https://leetcode.com/problems/find-the-maximum-length-of-valid-subsequence-ii/
// Submission 2206765346 — Accepted, Go
//
// My thinking: same idea as the Python version — for each
// target pair-sum val mod k, a DP over remainders: an element
// of remainder r extends subsequences ending in (val - r) % k.

func maximumLength(nums []int, k int) int {
    ans := 0
    for val := 0; val < k; val++ {
        dp := make([]int, k)
        for _, x := range nums {
            r := x % k
            need := (val - r + k) % k
            cand := 1
            if dp[need] > 0 {
                cand = dp[need] + 1
            }
            if cand > dp[r] {
                dp[r] = cand
            }
        }
        for _, v := range dp {
            if v > ans {
                ans = v
            }
        }
    }
    return ans
}
