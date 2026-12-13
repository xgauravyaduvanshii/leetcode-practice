// LeetCode 3170. Lexicographically Minimum String After Removing Stars — Medium
// https://leetcode.com/problems/lexicographically-minimum-string-after-removing-stars/
// Submission 2206749653 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — each '*'
// deletes the smallest letter still present (rightmost of
// those); per-letter position stacks and counts track the
// survivors, and the un-removed letters joined in order give
// the answer.

class Solution {
    fun clearStars(s: String): String {
        val st = ArrayList<Char>()
        val removed = ArrayList<Boolean>()
        val pos = Array(26) { ArrayList<Int>() }
        val cnt = IntArray(26)
        for (ch in s) {
            if (ch == '*') {
                for (c in 0 until 26) {
                    if (cnt[c] > 0) {
                        cnt[c]--
                        removed[pos[c].removeAt(pos[c].size - 1)] = true
                        break
                    }
                }
            } else {
                pos[ch - 'a'].add(st.size)
                cnt[ch - 'a']++
                st.add(ch)
                removed.add(false)
            }
        }
        val sb = StringBuilder()
        for (i in st.indices) if (!removed[i]) sb.append(st[i])
        return sb.toString()
    }
}
