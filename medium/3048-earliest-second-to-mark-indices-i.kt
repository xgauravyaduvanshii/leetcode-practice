// LeetCode 3048. Earliest Second to Mark Indices I — Medium
// https://leetcode.com/problems/earliest-second-to-mark-indices-i/
// Submission 2206402946 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — binary search the
// earliest feasible second; for a fixed deadline each index is
// marked at its last appearance within the deadline, and processing
// the indices in that order the running total of decrements plus
// marks must fit inside each index's last appearance second.
class Solution {
    fun earliestSecondToMarkIndices(nums: IntArray, changeIndices: IntArray): Int {
        val n = nums.size
        val m = changeIndices.size
        fun feasible(t: Int): Boolean {
            val last = IntArray(n) { -1 }
            for (s in 0 until t) {
                last[changeIndices[s] - 1] = s + 1
            }
            if (last.any { it == -1 }) return false
            var time = 0L
            for (i in (0 until n).sortedBy { last[it] }) {
                time += nums[i].toLong() + 1
                if (time > last[i]) return false
            }
            return true
        }
        var lo = 1
        var hi = m
        var ans = -1
        while (lo <= hi) {
            val mid = (lo + hi) / 2
            if (feasible(mid)) {
                ans = mid
                hi = mid - 1
            } else {
                lo = mid + 1
            }
        }
        return ans
    }
}
