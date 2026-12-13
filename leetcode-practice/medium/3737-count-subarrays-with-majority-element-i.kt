// LeetCode 3737. Count Subarrays With Majority Element I — Medium
// https://leetcode.com/problems/count-subarrays-with-majority-element-i/
// Submission 2208216069 — Accepted, Kotlin (1069/1069)
//
// My thinking: NOTE — this Kotlin version uses a different
// algorithm from the Python version (which counts earlier
// prefix sums smaller than the current one after mapping
// target to +1 and everything else to -1): I brute-force
// directly. For each left end I expand the right end one
// step at a time, counting how many times target appears
// in the window, and I count the subarray whenever
// 2 * count > length, which is exactly the strict-majority
// condition. With n <= 1000 the O(n^2) scan is fast
// enough, using O(1) extra space.
class Solution {
    fun countMajoritySubarrays(nums: IntArray, target: Int): Int {
        var ans = 0
        val n = nums.size
        for (left in 0 until n) {
            var count = 0
            for (right in left until n) {
                if (nums[right] == target) {
                    count++
                }
                if (2 * count > right - left + 1) {
                    ans++
                }
            }
        }
        return ans
    }
}
