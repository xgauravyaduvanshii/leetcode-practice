// LeetCode 3081. Replace Question Marks in String to Minimize Its Value — Medium
// https://leetcode.com/problems/replace-question-marks-in-string-to-minimize-its-value/
// Submission 2206420126 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — a letter appearing
// c times costs c * (c - 1) / 2, so each '?' goes to a letter with
// the smallest current count; a min-heap ordered by (count, letter)
// hands those out and keeps the result lexicographically smallest
// among the minimum-value strings.
class Solution {
    fun minimizeStringValue(s: String): String {
        val cnt = IntArray(26)
        for (ch in s) if (ch != '?') cnt[ch - 'a']++
        val pq = java.util.PriorityQueue<Pair<Int, Int>>(compareBy({ it.first }, { it.second }))
        for (i in 0 until 26) pq.add(cnt[i] to i)
        val res = StringBuilder()
        for (ch in s) {
            if (ch == '?') {
                val (c, i) = pq.poll()
                res.append('a' + i)
                pq.add(c + 1 to i)
            } else {
                res.append(ch)
            }
        }
        return res.toString()
    }
}
