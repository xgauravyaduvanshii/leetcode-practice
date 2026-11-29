// LeetCode 2919. Minimum Increment Operations to Make Array Beautiful — Medium
// https://leetcode.com/problems/minimum-increment-operations-to-make-array-beautiful/
// Submission 2206020802 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — raising element i
// costs max(0, k - nums[i]); dp[i] is the cheapest way to make the
// prefix up to i beautiful with i raised, from the cheapest of the
// three previous dp values. The answer is the cheapest of the last
// three dp values.
class Solution {
    fun minIncrementOperations(nums: IntArray, k: Int): Long {
        val n = nums.size
        val cost = LongArray(n) { i -> maxOf(0, k - nums[i]).toLong() }
        val dp = LongArray(n)
        dp[0] = cost[0]
        dp[1] = cost[1]
        dp[2] = cost[2]
        for (i in 3 until n) {
            dp[i] = cost[i] + minOf(dp[i - 1], dp[i - 2], dp[i - 3])
        }
        return minOf(dp[n - 1], dp[n - 2], dp[n - 3])
    }
}
