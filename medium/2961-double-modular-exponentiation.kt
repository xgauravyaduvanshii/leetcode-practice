// LeetCode 2961. Double Modular Exponentiation — Medium
// https://leetcode.com/problems/double-modular-exponentiation/
// Submission 2206136079 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — for each
// quadruple [a, b, c, m] compute ((a^b) mod 10)^c mod m with a
// small binary modular exponentiation helper (64-bit intermediates
// so the multiplication cannot overflow) and keep the indices
// that equal the target.
class Solution {
    fun getGoodIndices(variables: Array<IntArray>, target: Int): List<Int> {
        val res = mutableListOf<Int>()
        for ((i, v) in variables.withIndex()) {
            if (modPow(modPow(v[0], v[1], 10), v[2], v[3]) == target) {
                res.add(i)
            }
        }
        return res
    }

    private fun modPow(base: Int, exp: Int, mod: Int): Int {
        var result = 1L
        var b = base.toLong() % mod
        var e = exp
        while (e > 0) {
            if (e % 2 == 1) result = result * b % mod
            b = b * b % mod
            e /= 2
        }
        return result.toInt()
    }
}
