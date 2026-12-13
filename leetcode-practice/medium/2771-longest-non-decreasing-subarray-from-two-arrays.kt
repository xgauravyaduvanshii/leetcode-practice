// LeetCode 2771. Longest Non-decreasing Subarray From Two Arrays — Medium
// https://leetcode.com/problems/longest-non-decreasing-subarray-from-two-arrays/
// Submission 2205264571 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — two running
// lengths for the subarrays ending at i with nums1[i] or
// nums2[i], each extended from whichever previous choice is
// no larger.
class Solution {
    fun maxNonDecreasingLength(nums1: IntArray, nums2: IntArray): Int {
        val n = nums1.size
        var a = 1
        var b = 1
        var ans = 1
        for (i in 1 until n) {
            var na = 1
            var nb = 1
            if (nums1[i - 1] <= nums1[i]) na = maxOf(na, a + 1)
            if (nums2[i - 1] <= nums1[i]) na = maxOf(na, b + 1)
            if (nums1[i - 1] <= nums2[i]) nb = maxOf(nb, a + 1)
            if (nums2[i - 1] <= nums2[i]) nb = maxOf(nb, b + 1)
            a = na
            b = nb
            ans = maxOf(ans, a, b)
        }
        return ans
    }
}
