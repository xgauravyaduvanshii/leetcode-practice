// LeetCode 3583. Count Special Triplets — Medium
// https://leetcode.com/problems/count-special-triplets/
// Submission 2207838715 — Accepted, Kotlin (1121/1121)
//
// My thinking: same idea as the Python version — a special
// triplet needs 2x on both sides of its middle element x, so one
// scan keeps frequency counts of the elements seen so far (left)
// and of the elements still to come (right); at each x I first
// drop x itself from the right count, then add
// left[2x] * right[2x] to the answer. Counts and their products
// can pass Int range, so the arithmetic runs in Long and only the
// final answer (already reduced mod 1e9+7) is cast back to Int.
class Solution {
    fun specialTriplets(nums: IntArray): Int {
        val MOD = 1_000_000_007L
        val right = HashMap<Int, Long>()
        for (x in nums) {
            right[x] = (right[x] ?: 0L) + 1
        }
        val left = HashMap<Int, Long>()
        var ans = 0L
        for (x in nums) {
            right[x] = right[x]!! - 1  // x itself is the middle, not a side element
            ans = (ans + (left[2 * x] ?: 0L) * (right[2 * x] ?: 0L)) % MOD
            left[x] = (left[x] ?: 0L) + 1
        }
        return ans.toInt()
    }
}
