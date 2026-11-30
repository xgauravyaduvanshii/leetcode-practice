// LeetCode 3212. Count Submatrices With Equal Frequency of X and Y — Medium
// https://leetcode.com/problems/count-submatrices-with-equal-frequency-of-x-and-y/
// Submission 2206770604 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — submatrices
// are anchored at (0, 0); running per-column X/Y counts plus
// running row totals give each prefix rectangle's counts in
// O(1), and it counts when X equals Y and both are positive.

class Solution {
    fun numberOfSubmatrices(grid: Array<CharArray>): Int {
        val m = grid.size
        val n = grid[0].size
        val colX = IntArray(n)
        val colY = IntArray(n)
        var ans = 0
        for (i in 0 until m) {
            var curX = 0
            var curY = 0
            for (j in 0 until n) {
                if (grid[i][j] == 'X') colX[j]++
                else if (grid[i][j] == 'Y') colY[j]++
                curX += colX[j]
                curY += colY[j]
                if (curX == curY && curX > 0) ans++
            }
        }
        return ans
    }
}
