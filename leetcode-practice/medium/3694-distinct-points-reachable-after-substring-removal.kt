// LeetCode 3694. Distinct Points Reachable After Substring Removal — Medium
// https://leetcode.com/problems/distinct-points-reachable-after-substring-removal/
// Submission 2208177538 — Accepted, Kotlin (623/623)
//
// My thinking: same idea as the Python version — removing
// a substring only changes the final point by the moves
// that were removed. Let (tx, ty) be the total displacement
// of the whole string (R count minus L count, U count minus
// D count). For a window s[l..l+k-1] with displacement
// (wx, wy), removing it leaves the final point at
// (tx - wx, ty - wy). I compute the first window's
// displacement directly, then slide the window one step at
// a time — dropping s[l-1] and adding s[l+k-1] — updating
// (wx, wy) with a small move table, and collect each
// resulting point in a set. The answer is the size of the
// set. O(n) time, O(n) extra space for the set.
class Solution {
    fun distinctPoints(s: String, k: Int): Int {
        val move = mapOf('U' to Pair(0, 1), 'D' to Pair(0, -1), 'L' to Pair(-1, 0), 'R' to Pair(1, 0))
        val tx = s.count { it == 'R' } - s.count { it == 'L' }
        val ty = s.count { it == 'U' } - s.count { it == 'D' }
        var wx = 0
        var wy = 0
        for (c in s.substring(0, k)) {
            val (dx, dy) = move.getValue(c)
            wx += dx
            wy += dy
        }
        val points = HashSet<Pair<Int, Int>>()
        points.add(Pair(tx - wx, ty - wy))
        for (l in 1..s.length - k) {
            val (outDx, outDy) = move.getValue(s[l - 1])
            val (inDx, inDy) = move.getValue(s[l + k - 1])
            wx += inDx - outDx
            wy += inDy - outDy
            points.add(Pair(tx - wx, ty - wy))
        }
        return points.size
    }
}
