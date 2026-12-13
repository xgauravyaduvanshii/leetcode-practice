// LeetCode 3148. Maximum Difference Score in a Grid — Medium
// https://leetcode.com/problems/maximum-difference-score-in-a-grid/
// Submission 2206735787 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — keep a
// prefix-minimum table (each cell the minimum of itself and the
// prefix minima above and to the left); the best score ending at
// a cell is its value minus that minimum, and the answer is the
// largest such score.

class Solution {
    fun maxScore(grid: List<List<Int>>): Int {
        val m = grid.size
        val n = grid[0].size
        val INF = 1000000000000000000L
        val pref = Array(m) { LongArray(n) { INF } }
        var ans = -INF
        for (i in 0 until m) {
            for (j in 0 until n) {
                var best = INF
                if (i > 0) best = minOf(best, pref[i - 1][j])
                if (j > 0) best = minOf(best, pref[i][j - 1])
                if (best < INF) ans = maxOf(ans, grid[i][j].toLong() - best)
                var cur = grid[i][j].toLong()
                if (i > 0) cur = minOf(cur, pref[i - 1][j])
                if (j > 0) cur = minOf(cur, pref[i][j - 1])
                pref[i][j] = cur
            }
        }
        return ans.toInt()
    }
}
