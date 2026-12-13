// LeetCode 3933. Largest Local Values in a Matrix II — Medium
// https://leetcode.com/problems/largest-local-values-in-a-matrix-ii/
// Submission 2208910543 — Accepted, Kotlin (706/706 testcases)
//
// My thinking: same idea as the Python version — a cell with value
// x is a local maximum exactly when no cell with a value greater
// than x sits inside its square of Chebyshev radius x, apart from
// the square's four corner cells, which the statement tells me to
// ignore. For each distinct value x I build one 2D prefix sum over
// the cells holding a value greater than x, which lets me count
// such cells inside any square in constant time; I then subtract
// any of the four corners that hold a value greater than x, and
// the cell is a local maximum when nothing is left. I only test
// the cells that actually hold the value x.
class Solution {
    fun countLocalMaximums(matrix: Array<IntArray>): Int {
        val n = matrix.size
        val m = matrix[0].size
        val positions = HashMap<Int, MutableList<Pair<Int, Int>>>()
        for (i in 0 until n) {
            for (j in 0 until m) {
                val v = matrix[i][j]
                if (v != 0) positions.getOrPut(v) { mutableListOf() }.add(i to j)
            }
        }
        var ans = 0
        for ((x, cells) in positions) {
            // 2D prefix sum of cells with value greater than x.
            val ps = Array(n + 1) { IntArray(m + 1) }
            for (i in 0 until n) {
                for (j in 0 until m) {
                    ps[i + 1][j + 1] = (if (matrix[i][j] > x) 1 else 0) +
                        ps[i][j + 1] + ps[i + 1][j] - ps[i][j]
                }
            }
            for ((i, j) in cells) {
                val r1 = maxOf(0, i - x)
                val r2 = minOf(n - 1, i + x)
                val c1 = maxOf(0, j - x)
                val c2 = minOf(m - 1, j + x)
                var greater = ps[r2 + 1][c2 + 1] - ps[r1][c2 + 1] -
                    ps[r2 + 1][c1] + ps[r1][c1]
                // The four corner cells of the square are ignored.
                for ((rr, cc) in listOf(i - x to j - x, i - x to j + x,
                                        i + x to j - x, i + x to j + x)) {
                    if (rr in 0 until n && cc in 0 until m && matrix[rr][cc] > x) {
                        greater--
                    }
                }
                if (greater == 0) ans++
            }
        }
        return ans
    }
}
