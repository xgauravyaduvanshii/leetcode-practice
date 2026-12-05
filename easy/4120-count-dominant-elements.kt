// LeetCode 4120. Count Dominant Elements — Easy
// https://leetcode.com/problems/count-dominant-elements/
// Submission 2209668474 — Accepted, Kotlin (938/938 testcases)
//
// My thinking: same idea as the Python version — an element is
// dominant when it is at least the average of its neighbours, so I
// compare the value times the neighbour count against the neighbour
// sum and stay in integers. A lone element with no neighbours is
// dominant by definition.
class Solution {
    fun countDominantElements(nums: IntArray): Int {
        var count = 0
        for (i in nums.indices) {
            var sum = 0
            var neighbours = 0
            if (i > 0) {
                sum += nums[i - 1]
                neighbours++
            }
            if (i + 1 < nums.size) {
                sum += nums[i + 1]
                neighbours++
            }
            if (neighbours == 0 || nums[i] * neighbours >= sum) {
                count++
            }
        }
        return count
    }
}
