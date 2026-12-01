// LeetCode 3234. Count the Number of Substrings With Dominant Ones — Medium
// https://leetcode.com/problems/count-the-number-of-substrings-with-dominant-ones/
// Submission 2206943672 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — a valid substring
// holds at most sqrt(n) zeros, so for each left edge I walk the
// zero counts z = 0..sqrt(n) and count the right edges that sit
// between the z-th and (z+1)-th zero and reach length z^2 + z.

class Solution {
    fun numberOfSubstrings(s: String): Int {
        val n = s.length
        val zeros = ArrayList<Int>()
        for (i in s.indices) if (s[i] == '0') zeros.add(i)
        val m = zeros.size
        val limit = kotlin.math.sqrt(n.toDouble()).toInt() + 1
        var ans = 0L
        var k = 0
        for (l in 0 until n) {
            while (k < m && zeros[k] < l) k++
            val nxt = if (k < m) zeros[k] else n
            ans += (nxt - l)
            for (z in 1..limit) {
                if (k + z - 1 >= m) break
                val need = l + z * z + z - 1
                if (need >= n) break
                var lo = zeros[k + z - 1]
                if (need > lo) lo = need
                val hi = if (k + z < m) zeros[k + z] - 1 else n - 1
                if (hi >= lo) ans += (hi - lo + 1)
            }
        }
        return ans.toInt()
    }
}
