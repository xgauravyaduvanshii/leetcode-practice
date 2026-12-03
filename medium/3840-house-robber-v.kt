// LeetCode 3840. House Robber V — Medium
// https://leetcode.com/problems/house-robber-v/
// Submission 2208710283 — Accepted, Kotlin (1014/1014)
//
// My thinking: this is the classic house-robber DP with one twist —
// neighbours may both be robbed, but only when their colours differ.
// Let dp[i] be the best haul using houses 0..i. Either I skip house i
// (then the answer is dp[i-1]) or I take it: if its colour differs
// from house i-1, the best haul before it is dp[i-1] itself, since
// taking i-1 as well is allowed; if the colours match, I must skip
// i-1 and fall back to dp[i-2]. So dp[i] is the max of skipping i and
// taking i with the right predecessor. Only the last two dp values
// matter, so two variables are enough and the whole thing is O(n).
class Solution {
    fun rob(nums: IntArray, colors: IntArray): Long {
        val n = nums.size
        if (n == 1) return nums[0].toLong()
        var dpPrev2 = 0L // dp[i-2]
        var dpPrev1 = nums[0].toLong() // dp[0]
        for (i in 1 until n) {
            val take = if (colors[i] != colors[i - 1]) nums[i].toLong() + dpPrev1
                       else nums[i].toLong() + dpPrev2
            val cur = maxOf(dpPrev1, take)
            dpPrev2 = dpPrev1
            dpPrev1 = cur
        }
        return dpPrev1
    }
}
