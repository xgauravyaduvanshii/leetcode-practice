// LeetCode 3788. Maximum Score of a Split — Medium
// https://leetcode.com/problems/maximum-score-of-a-split/
// Submission 2208540580 — Accepted, Kotlin (580/580)
//
// My thinking: the score of a split at i is the prefix sum up to i
// minus the minimum of the suffix after i. I precompute the suffix
// minimum from the right in one pass, then sweep i from the left,
// growing the prefix sum and taking the best prefix-minus-suffix
// value. Both passes are linear, so the whole thing is O(n).
class Solution {
    fun maximumScore(nums: IntArray): Long {
        val n = nums.size
        val suf = LongArray(n)
        var cur = Long.MAX_VALUE
        for (i in n - 1 downTo 0) {
            cur = minOf(cur, nums[i].toLong())
            suf[i] = cur
        }
        var ans = Long.MIN_VALUE
        var pref = 0L
        for (i in 0 until n - 1) {
            pref += nums[i]
            ans = maxOf(ans, pref - suf[i + 1])
        }
        return ans
    }
}
