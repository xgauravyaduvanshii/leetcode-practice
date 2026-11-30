// LeetCode 3192. Minimum Operations to Make Binary Array Elements Equal to One II — Medium
// https://leetcode.com/problems/minimum-operations-to-make-binary-array-elements-equal-to-one-ii/
// Submission 2206759793 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — a flip hits a
// whole suffix, so sweep left to right with the flip parity so
// far; when the effective value at a position is 0, flip here
// (forced — nothing later can fix this position) and toggle the
// parity.

class Solution {
    fun minOperations(nums: IntArray): Int {
        var flips = 0
        var ops = 0
        for (v in nums) {
            if ((v xor (flips and 1)) == 0) {
                ops++
                flips++
            }
        }
        return ops
    }
}
