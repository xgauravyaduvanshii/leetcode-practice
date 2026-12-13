// LeetCode 2915. Length of the Longest Subsequence That Sums to Target — Medium
// https://leetcode.com/problems/length-of-the-longest-subsequence-that-sums-to-target/
// Submission 2206015888 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — a 0/1 knapsack
// where each item is worth 1. dp[s] is the longest subsequence
// summing to s, updated backwards so each number is used once;
// dp[target] is the answer, or -1 when unreachable.
function lengthOfLongestSubsequence(nums: number[], target: number): number {
    const dp: number[] = new Array(target + 1).fill(-1e9);
    dp[0] = 0;
    for (const num of nums) {
        for (let s = target; s >= num; s--) {
            if (dp[s - num] >= 0) {
                dp[s] = Math.max(dp[s], dp[s - num] + 1);
            }
        }
    }
    return dp[target] >= 0 ? dp[target] : -1;
};
