// LeetCode 2825. Make String a Subsequence Using Cyclic Increments — Medium
// https://leetcode.com/problems/make-string-a-subsequence-using-cyclic-increments/
// Submission 2205325791 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — greedy two
// pointers, matching each str2 character with the same str1
// character or its cyclic next letter.
class Solution {
    fun canMakeSubsequence(str1: String, str2: String): Boolean {
        var j = 0
        for (ch in str1) {
            if (j == str2.length) break
            val nxt = if (ch == 'z') 'a' else ch + 1
            if (ch == str2[j] || nxt == str2[j]) j++
        }
        return j == str2.length
    }
}
