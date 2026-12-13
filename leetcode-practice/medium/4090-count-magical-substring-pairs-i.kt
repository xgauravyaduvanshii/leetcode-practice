// LeetCode 4090. Count Magical Substring Pairs I — Medium
// https://leetcode.com/problems/count-magical-substring-pairs-i/
// Submission 2209470579 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — for a split after j,
// a magical pair needs the left part s[i..j] and the right part
// s[j+1..k] to have the same number of distinct characters. I
// precompute right[start][d], the number of substrings starting at
// `start` with exactly d distinct characters. Then for each left
// start i and split j I add right[j+1][d], where d is the distinct
// count of s[i..j]. Summing over all i, j counts every triplet once.
class Solution {
    fun countMagicalPairs(s: String): Int {
        val n = s.length
        val right = Array(n + 1) { IntArray(27) }
        for (start in 0 until n) {
            val freq = IntArray(26)
            var distinct = 0
            for (end in start until n) {
                val c = s[end] - 'a'
                if (freq[c] == 0) distinct++
                freq[c]++
                right[start][distinct]++
            }
        }
        var ans = 0L
        for (i in 0 until n) {
            val freq = IntArray(26)
            var distinct = 0
            for (j in i until n - 1) {
                val c = s[j] - 'a'
                if (freq[c] == 0) distinct++
                freq[c]++
                ans += right[j + 1][distinct]
            }
        }
        return ans.toInt()
    }
}
