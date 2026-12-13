// LeetCode 3914. Minimum Operations to Make Array Non Decreasing — Medium
// https://leetcode.com/problems/minimum-operations-to-make-array-non-decreasing/
// Submission 2208896150 — Accepted, Kotlin (999/999 testcases)
//
// My thinking: same idea as the Python version — an operation
// raises a whole subarray, so to fix a drop between two neighbours
// I must raise everything from the lower element onward, raising
// just that suffix by the size of the drop. Raising a suffix never
// changes any later drop, because both sides of it rise together,
// and it can only shrink the drop before it, so each drop can be
// fixed on its own and the costs simply add up. The minimum total
// cost is therefore the sum of all positive drops
// nums[i-1] - nums[i], one linear pass, O(n) time. A Long is used
// because the total can exceed 32 bits.
class Solution {
    fun minOperations(nums: IntArray): Long {
        var total = 0L
        for (i in 1 until nums.size) {
            if (nums[i] < nums[i - 1]) total += (nums[i - 1] - nums[i]).toLong()
        }
        return total
    }
}
