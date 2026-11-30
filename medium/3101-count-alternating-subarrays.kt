// LeetCode 3101. Count Alternating Subarrays — Medium
// https://leetcode.com/problems/count-alternating-subarrays/
// Submission 2206669301 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — track the length
// of the alternating run ending at each position (grows while
// neighbours differ, resets to one on an equal pair); the run
// length is how many alternating subarrays end at this position.

class Solution {
    fun countAlternatingSubarrays(nums: IntArray): Long {
        var ans: Long = 0
        var run: Long = 0
        var prev = -1
        for (x in nums) {
            if (x != prev) { run++ } else { run = 1 }
            prev = x
            ans += run
        }
        return ans
    }
}
