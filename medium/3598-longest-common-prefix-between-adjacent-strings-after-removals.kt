// LeetCode 3598. Longest Common Prefix Between Adjacent Strings After Removals — Medium
// https://leetcode.com/problems/longest-common-prefix-between-adjacent-strings-after-removals/
// Submission 2207862974 — Accepted, Kotlin (718/718)
//
// My thinking: same idea as the Python version — removing
// words[i] deletes only the two adjacent pairs touching i and
// creates at most one new pair, (i-1, i+1), so every other pair
// survives. I precompute the LCP of each adjacent pair once,
// plus prefix and suffix maxima over those values. The answer
// for i is the best surviving pair before i, the best surviving
// pair after i, or the LCP of the newly adjacent pair when both
// neighbours exist. With two or fewer words no pair can remain.
class Solution {
    fun longestCommonPrefix(words: Array<String>): IntArray {
        val n = words.size
        if (n <= 2) return IntArray(n)
        fun lcp(a: String, b: String): Int {
            var m = 0
            while (m < a.length && m < b.length && a[m] == b[m]) m++
            return m
        }
        val pair = IntArray(n - 1) { i -> lcp(words[i], words[i + 1]) }
        val pref = IntArray(n - 1) // pref[i] = max pair[0..i]
        val suf = IntArray(n - 1) // suf[i] = max pair[i..n-2]
        for (i in 0 until n - 1) {
            pref[i] = if (i == 0) pair[i] else maxOf(pref[i - 1], pair[i])
        }
        for (i in n - 2 downTo 0) {
            suf[i] = if (i == n - 2) pair[i] else maxOf(suf[i + 1], pair[i])
        }
        val ans = IntArray(n)
        for (i in 0 until n) {
            var best = 0
            if (i - 2 >= 0) best = maxOf(best, pref[i - 2])
            if (i + 1 <= n - 2) best = maxOf(best, suf[i + 1])
            if (i in 1 until n - 1) best = maxOf(best, lcp(words[i - 1], words[i + 1]))
            ans[i] = best
        }
        return ans
    }
}
