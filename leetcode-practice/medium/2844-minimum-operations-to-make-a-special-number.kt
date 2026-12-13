// LeetCode 2844. Minimum Operations to Make a Special Number — Medium
// https://leetcode.com/problems/minimum-operations-to-make-a-special-number/
// Submission 2205354226 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — a number
// divisible by 25 ends in 00, 25, 50 or 75; for each
// ending take the rightmost possible pair and count the
// deletions around it, falling back to keeping a single 0
// (n - 1) or deleting everything (n).
class Solution {
    fun minimumOperations(num: String): Int {
        val n = num.length
        var ans = n
        for ((first, last) in listOf('0' to '0', '2' to '5', '5' to '0', '7' to '5')) {
            val j = num.lastIndexOf(last)
            if (j <= 0) continue
            val i = num.lastIndexOf(first, j - 1)
            if (i < 0) continue
            ans = minOf(ans, (n - 1 - j) + (j - 1 - i))
        }
        if (ans == n) ans = if ('0' in num) n - 1 else n
        return ans
    }
}
