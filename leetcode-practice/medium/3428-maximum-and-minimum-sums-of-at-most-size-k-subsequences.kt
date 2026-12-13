// LeetCode 3428. Maximum and Minimum Sums of at Most Size K Subsequences — Medium
// https://leetcode.com/problems/maximum-and-minimum-sums-of-at-most-size-k-subsequences/
// Submission 2207349987 — Accepted, Kotlin

// My thinking: sort the array first. For an element to be the minimum
// of a subsequence, the other members must come from the larger
// elements to its right; for it to be the maximum, they must come from
// the smaller elements to its left. So each element nums[i] contributes
// nums[i] * (S(n - 1 - i) + S(i)), where S(m) is the number of ways to
// pick at most k - 1 elements out of m, i.e. sum_{t<k} C(m, t). That
// sum follows a one-step recurrence, S(m + 1) = 2 * S(m) - C(m, k - 1),
// because each term C(m + 1, t) splits into C(m, t) + C(m, t - 1), and
// the C(m, k - 1) term itself updates by one multiply and one modular
// inverse. One linear sweep therefore gives every S(m), and the whole
// answer is a single pass over the sorted array, all modulo 10^9 + 7.
class Solution {
    fun minMaxSums(nums: IntArray, k: Int): Int {
        val MOD = 1_000_000_007L
        nums.sort()
        val n = nums.size
        val K = k - 1
        val inv = LongArray(n + 2)
        inv[1] = 1L
        for (i in 2..n + 1) {
            inv[i] = MOD - (MOD / i) * inv[(MOD % i).toInt()] % MOD
        }
        // ssum[m] = sum_{t=0}^{K} C(m, t) mod MOD.
        val ssum = LongArray(n)
        var s = 1L
        var c = if (K == 0) 1L else 0L // c = C(m, K) for the current m.
        ssum[0] = 1L
        for (m in 0 until n - 1) {
            s = (2 * s - c) % MOD
            if (s < 0) s += MOD
            c = when {
                K == 0 -> 1L
                m + 1 < K -> 0L
                m + 1 == K -> 1L
                else -> c * (m + 1) % MOD * inv[m + 1 - K] % MOD
            }
            ssum[m + 1] = s
        }
        var ans = 0L
        for (i in nums.indices) {
            ans = (ans + (nums[i].toLong() % MOD) * (ssum[n - 1 - i] + ssum[i])) % MOD
        }
        return ans.toInt()
    }
}
