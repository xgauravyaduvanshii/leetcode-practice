// LeetCode 2904. Shortest and Lexicographically Smallest Beautiful String — Medium
// https://leetcode.com/problems/shortest-and-lexicographically-smallest-beautiful-string/
// Submission 2205995626 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — for each start,
// walk right until the substring holds exactly k ones, keep the
// shortest candidate, break ties lexicographically, and return ""
// when no substring has k ones.
class Solution {
    fun shortestBeautifulSubstring(s: String, k: Int): String {
        val n = s.length
        var best: String? = null
        for (i in 0 until n) {
            var cnt = 0
            for (j in i until n) {
                if (s[j] == '1') cnt++
                if (cnt == k) {
                    val cand = s.substring(i, j + 1)
                    if (best == null || cand.length < best.length || (cand.length == best.length && cand < best)) {
                        best = cand
                    }
                    break
                }
            }
        }
        return best ?: ""
    }
}
