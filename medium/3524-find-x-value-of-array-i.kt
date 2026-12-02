// LeetCode 3524. Find X Value of Array I — Medium
// https://leetcode.com/problems/find-x-value-of-array-i/
// Submission 2207672426 — Accepted, Kotlin (782/782)
//
// My thinking: same idea as the Python version — removing a
// non-overlapping prefix and suffix leaves exactly one contiguous
// subarray, so count subarrays by their product modulo k. Keep dp[r] =
// how many subarrays ending at the previous element have product
// congruent to r mod k; extending them by the new element x multiplies
// every residue by x % k, and the single-element subarray [x] adds one
// more to residue x % k. Add the ending-here counts into the answer
// as we go. Counts go in Long, since the number of subarrays can pass
// the Int range.
class Solution {
    fun resultArray(nums: IntArray, k: Int): LongArray {
        val res = LongArray(k)
        var dp = LongArray(k)
        for (x in nums) {
            val a = x % k
            val ndp = LongArray(k)
            for (r in 0 until k) {
                if (dp[r] != 0L) {
                    ndp[(r * a) % k] += dp[r]
                }
            }
            ndp[a]++
            dp = ndp
            for (r in 0 until k) {
                res[r] += dp[r]
            }
        }
        return res
    }
}
