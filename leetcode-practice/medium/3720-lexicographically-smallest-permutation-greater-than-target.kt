// LeetCode 3720. Lexicographically Smallest Permutation Greater Than Target — Medium
// https://leetcode.com/problems/lexicographically-smallest-permutation-greater-than-target/
// Submission 2208197409 — Accepted, Kotlin (761/761)
//
// My thinking: same idea as the Python version — I need
// the smallest permutation of s strictly greater than
// target, so I look for the rightmost position where I
// can make the answer larger while keeping everything
// before it equal. I count the letters of s, then try
// each bump position from right to left: I first check
// that the prefix target[0..pos-1] can be built from the
// available letters, then I place the smallest available
// letter larger than target[pos] at that position, and
// finally I fill the rest with the remaining letters in
// ascending order — the smallest possible tail. A later
// bump position keeps a longer prefix equal to target,
// so the first position that works (scanning from the
// right) gives the smallest answer. If no position works,
// no permutation of s beats target and I return "".
// O(n^2) time, O(n) extra space.
class Solution {
    fun lexGreaterPermutation(s: String, target: String): String {
        val counts = IntArray(26)
        for (c in s) {
            counts[c - 'a']++
        }
        val n = s.length
        for (pos in n - 1 downTo 0) {
            val remaining = counts.copyOf()
            var ok = true
            for (i in 0 until pos) {
                val idx = target[i] - 'a'
                if (remaining[idx] == 0) {
                    ok = false
                    break
                }
                remaining[idx]--
            }
            if (!ok) {
                continue
            }
            for (idx in target[pos] - 'a' + 1 until 26) {
                if (remaining[idx] > 0) {
                    remaining[idx]--
                    val sb = StringBuilder()
                    sb.append(target.substring(0, pos))
                    sb.append('a' + idx)
                    for (k in 0 until 26) {
                        repeat(remaining[k]) { sb.append('a' + k) }
                    }
                    return sb.toString()
                }
            }
        }
        return ""
    }
}
