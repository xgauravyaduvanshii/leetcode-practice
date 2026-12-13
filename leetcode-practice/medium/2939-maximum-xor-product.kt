// LeetCode 2939. Maximum Xor Product — Medium
// https://leetcode.com/problems/maximum-xor-product/
// Submission 2206047414 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — build the two
// results bit by bit from the top down. Equal bits in a and b set
// both result bits to 1; differing bits give the 1 to the smaller
// partial result, keeping the numbers balanced. Bits at or above n
// stay as they are in a and b.
class Solution {
    fun maximumXorProduct(a: Long, b: Long, n: Int): Int {
        val MOD = 1_000_000_007L
        var A = 0L
        var B = 0L
        for (i in 49 downTo 0) {
            val abit = (a shr i) and 1L
            val bbit = (b shr i) and 1L
            val abit2: Long
            val bbit2: Long
            if (i >= n) {
                abit2 = abit
                bbit2 = bbit
            } else if (abit == bbit) {
                abit2 = 1L
                bbit2 = 1L
            } else if (A < B) {
                abit2 = 1L
                bbit2 = 0L
            } else {
                abit2 = 0L
                bbit2 = 1L
            }
            A = (A shl 1) or abit2
            B = (B shl 1) or bbit2
        }
        return ((A % MOD) * (B % MOD) % MOD).toInt()
    }
}
