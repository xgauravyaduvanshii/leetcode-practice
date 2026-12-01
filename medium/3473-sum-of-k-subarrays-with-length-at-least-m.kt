// LeetCode 3473. Sum of K Subarrays With Length at Least M — Medium
// https://leetcode.com/problems/sum-of-k-subarrays-with-length-at-least-m/
// Submission 2207454779 — Accepted, Kotlin

// My thinking: prefix sums turn any subarray sum into pref[i] - pref[j],
// so picking k non-overlapping subarrays of length at least m is a DP
// over the prefix: dp[i][t] is the best sum using t subarrays inside the
// first i elements. Either element i is unused (dp[i-1][t]) or a subarray
// ends at i, starting after some split j <= i - m, giving
// dp[j][t-1] + pref[i] - pref[j]. The second term splits into pref[i]
// plus (dp[j][t-1] - pref[j]), and that bracket only depends on j, so
// I keep a running best[t] over all split points that have become
// eligible as i grows. Only the last m DP rows are ever needed — the
// oldest one is exactly the split point becoming eligible now — so the
// whole thing runs in O(n*k) time and O(m*k) memory.
class Solution {
    fun maxSum(nums: IntArray, k: Int, m: Int): Int {
        val n = nums.size
        val pref = LongArray(n + 1)
        for (i in nums.indices) pref[i + 1] = pref[i] + nums[i]
        val NEG = Long.MIN_VALUE / 4
        // dp[t]: best sum using t subarrays among the elements seen so far.
        val dp = LongArray(k + 1) { NEG }
        dp[0] = 0L
        // best[t]: max of dp_at_j[t-1] - pref[j] over eligible split points j.
        val best = LongArray(k + 1) { NEG }
        // Last m dp rows; the oldest is the split point eligible at this i.
        val rows = ArrayDeque<LongArray>()
        rows.addLast(dp)
        for (i in 1..n) {
            if (i - m >= 0) {
                val rowJ = rows.first()
                val pj = pref[i - m]
                for (t in 1..k) {
                    if (rowJ[t - 1] != NEG) {
                        val cand = rowJ[t - 1] - pj
                        if (cand > best[t]) best[t] = cand
                    }
                }
            }
            val prev = rows.last()
            val cur = LongArray(k + 1) { NEG }
            cur[0] = 0L
            for (t in 1..k) {
                var v = prev[t]
                if (best[t] != NEG) {
                    val take = pref[i] + best[t]
                    if (take > v) v = take
                }
                cur[t] = v
            }
            rows.addLast(cur)
            if (rows.size > m) rows.removeFirst()
        }
        return rows.last()[k].toInt()
    }
}
