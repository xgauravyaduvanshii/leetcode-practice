// LeetCode 3012. Minimize Length of Array Using Operations — Medium
// https://leetcode.com/problems/minimize-length-of-array-using-operations/
// Submission 2206357084 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — if any number is not
// a multiple of the minimum, a remainder step creates a smaller
// positive number and the array can be shrunk to length 1; otherwise
// every number is a multiple of the minimum and cnt copies of it
// collapse pairwise into (cnt + 1) / 2 elements.
class Solution {
    fun minimumArrayLength(nums: IntArray): Int {
        var mn = nums[0]
        for (x in nums) if (x < mn) mn = x
        for (x in nums) {
            if (x % mn != 0) return 1
        }
        var cnt = 0
        for (x in nums) if (x == mn) cnt++
        return (cnt + 1) / 2
    }
}
