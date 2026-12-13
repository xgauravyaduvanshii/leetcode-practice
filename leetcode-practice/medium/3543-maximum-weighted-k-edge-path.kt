// LeetCode 3543. Maximum Weighted K-Edge Path — Medium
// https://leetcode.com/problems/maximum-weighted-k-edge-path/
// Submission 2207698079 — Accepted, Kotlin (959/959)
//
// My thinking: same idea as the Python version — only sums below t
// can ever be the answer, and t is at most 600, so I keep a boolean
// table of which sums are reachable at each node for paths of the
// current length. A path may start at any node, so every node starts
// with only sum 0 reachable. Each of the k steps extends every
// reachable sum along each outgoing edge by the edge weight,
// dropping anything reaching t or more. After k steps the answer is
// the highest reachable sum anywhere, or -1 when nothing is
// reachable.
class Solution {
    fun maxWeight(n: Int, edges: Array<IntArray>, k: Int, t: Int): Int {
        var dp = Array(n) { BooleanArray(t) }
        for (v in 0 until n) {
            dp[v][0] = true
        }
        repeat(k) {
            val ndp = Array(n) { BooleanArray(t) }
            for ((u, v, w) in edges) {
                for (s in 0 until t - w) {
                    if (dp[u][s]) {
                        ndp[v][s + w] = true
                    }
                }
            }
            dp = ndp
        }
        for (s in t - 1 downTo 0) {
            for (v in 0 until n) {
                if (dp[v][s]) {
                    return s
                }
            }
        }
        return -1
    }
}
