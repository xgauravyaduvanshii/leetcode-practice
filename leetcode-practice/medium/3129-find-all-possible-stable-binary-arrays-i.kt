// LeetCode 3129. Find All Possible Stable Binary Arrays I — Medium
// https://leetcode.com/problems/find-all-possible-stable-binary-arrays-i/
// Submission 2206718025 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — A[z][o] counts
// stable arrays ending in 0, B[z][o] ending in 1, each a sliding
// window sum (length `limit`) of the opposite table, kept O(1)
// with prefix sums; single-run base cases add one each, all
// arithmetic mod 1e9+7.

class Solution {
    fun numberOfStableArrays(zero: Int, one: Int, limit: Int): Int {
        val mod = 1000000007L
        fun norm(x: Long): Long {
            val r = x % mod
            return if (r < 0) r + mod else r
        }
        val a = Array(zero + 1) { LongArray(one + 1) }
        val b = Array(zero + 1) { LongArray(one + 1) }
        val prefB = Array(zero + 1) { LongArray(one + 1) }
        val prefA = Array(zero + 1) { LongArray(one + 1) }
        for (z in 0..zero) {
            for (o in 0..one) {
                if (z == 0 && o == 0) continue
                if (z > 0) {
                    var total = prefB[z - 1][o]
                    if (z - limit - 1 >= 0) total -= prefB[z - limit - 1][o]
                    var v = total
                    if (o == 0 && z <= limit) v += 1
                    a[z][o] = norm(v)
                }
                if (o > 0) {
                    var total = prefA[z][o - 1]
                    if (o - limit - 1 >= 0) total -= prefA[z][o - limit - 1]
                    var v = total
                    if (z == 0 && o <= limit) v += 1
                    b[z][o] = norm(v)
                }
                prefB[z][o] = norm((if (z > 0) prefB[z - 1][o] else 0L) + b[z][o])
                prefA[z][o] = norm((if (o > 0) prefA[z][o - 1] else 0L) + a[z][o])
            }
        }
        return norm(a[zero][one] + b[zero][one]).toInt()
    }
}
