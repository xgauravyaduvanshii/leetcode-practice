// LeetCode 2799. Count Complete Subarrays in an Array — Medium
// https://leetcode.com/problems/count-complete-subarrays-in-an-array/
// Submission 2205296168 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — slide a
// window until it holds all k distinct values, then every
// extension of the right end is complete, so add n - right
// and move the left end forward.
class Solution {
    fun countCompleteSubarrays(nums: IntArray): Int {
        val k = nums.toSet().size
        val n = nums.size
        val cnt = HashMap<Int, Int>()
        var ans = 0
        var left = 0
        for (right in nums.indices) {
            val v = nums[right]
            cnt[v] = (cnt[v] ?: 0) + 1
            while (cnt.size == k) {
                ans += n - right
                val lv = nums[left]
                val c = cnt[lv]!! - 1
                if (c == 0) cnt.remove(lv) else cnt[lv] = c
                left++
            }
        }
        return ans
    }
}
