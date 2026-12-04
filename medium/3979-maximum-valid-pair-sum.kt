// LeetCode 3979. Maximum Valid Pair Sum — Medium
// https://leetcode.com/problems/maximum-valid-pair-sum/
// Submission 2209130722 — Accepted, Kotlin
//
// My thinking: a valid pair is (i, j) with j - i >= k, so for each
// right index j the best partner is the largest nums[i] among all
// i <= j - k. I sweep j from k upward, keeping that running best
// in a single variable and updating it with nums[j - k] before I
// use it — that is the only new candidate that becomes allowed at
// this j. The answer is the best sum of the running best and nums[j].
class Solution {
    fun maxValidPairSum(nums: IntArray, k: Int): Int {
        var best = nums[0]
        var ans = Int.MIN_VALUE
        for (j in k until nums.size) {
            best = maxOf(best, nums[j - k])
            ans = maxOf(ans, best + nums[j])
        }
        return ans
    }
}
