// LeetCode 3380. Maximum Area Rectangle With Point Constraints I — Medium
// https://leetcode.com/problems/maximum-area-rectangle-with-point-constraints-i/
// Submission 2207271066 — Accepted, Kotlin (1002/1002)
//
// My thinking:
// Same idea as the Python version. There are at most 10 points, so I
// simply try every rectangle. An axis-aligned rectangle is fixed by
// two x-coordinates and two y-coordinates, and it only counts when all
// four corners are among the given points. It is valid only when no
// other point lies inside it or on its border — every other point must
// sit strictly outside the x-range or the y-range. I keep the largest
// area over all valid rectangles, or -1 when there is none.
class Solution {
    fun maxRectangleArea(points: Array<IntArray>): Int {
        // Points encoded as x * 128 + y (coordinates are at most 100).
        val pts = points.map { it[0] * 128 + it[1] }.toSet()
        val xs = points.map { it[0] }.distinct().sorted()
        val ys = points.map { it[1] }.distinct().sorted()
        var best = -1
        for (i in xs.indices) {
            for (j in i + 1 until xs.size) {
                val (x1, x2) = xs[i] to xs[j]
                for (p in ys.indices) {
                    for (q in p + 1 until ys.size) {
                        val (y1, y2) = ys[p] to ys[q]
                        if (x1 * 128 + y1 !in pts || x1 * 128 + y2 !in pts) continue
                        if (x2 * 128 + y1 !in pts || x2 * 128 + y2 !in pts) continue
                        // No other point may lie inside or on the border.
                        var ok = true
                        for (pt in points) {
                            val (x, y) = pt[0] to pt[1]
                            if (x in x1..x2 && y in y1..y2) {
                                val isCorner = (x == x1 || x == x2) && (y == y1 || y == y2)
                                if (!isCorner) {
                                    ok = false
                                    break
                                }
                            }
                        }
                        if (ok) best = maxOf(best, (x2 - x1) * (y2 - y1))
                    }
                }
            }
        }
        return best
    }
}
