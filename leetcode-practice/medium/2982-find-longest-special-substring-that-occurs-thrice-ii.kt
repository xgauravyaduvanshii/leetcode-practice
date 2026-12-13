// LeetCode 2982. Find Longest Special Substring That Occurs Thrice II — Medium
// https://leetcode.com/problems/find-longest-special-substring-that-occurs-thrice-ii/
// Submission 2206268572 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — a special
// substring is one repeated letter, so the answer is decided per
// letter by its three longest runs. From the longest run I can take
// a substring of length run - 2 (three copies inside one run); from
// the top two runs I can take min(longest - 1, second); and from the
// top three runs I can take the third run's full length. The best of
// these over all letters is the answer, or -1 when nothing reaches
// even length 1.
class Solution {
    fun maximumLength(s: String): Int {
        val runs = Array(26) { mutableListOf<Int>() }
        var i = 0
        val n = s.length
        while (i < n) {
            var j = i
            while (j < n && s[j] == s[i]) j++
            runs[s[i] - 'a'].add(j - i)
            i = j
        }
        var ans = -1
        for (lst in runs) {
            if (lst.isEmpty()) continue
            val sorted = lst.sortedDescending()
            val l1 = sorted[0]
            if (l1 >= 3) ans = maxOf(ans, l1 - 2)
            if (sorted.size >= 2) ans = maxOf(ans, minOf(l1 - 1, sorted[1]))
            if (sorted.size >= 3) ans = maxOf(ans, sorted[2])
        }
        return if (ans > 0) ans else -1
    }
}
