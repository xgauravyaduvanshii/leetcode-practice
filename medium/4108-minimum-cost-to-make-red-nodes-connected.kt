// LeetCode 4108. Minimum Cost to Make Red Nodes Connected — Medium
// https://leetcode.com/problems/minimum-cost-to-make-red-nodes-connected/
// Submission 2209502750 — Accepted, Kotlin
//
// My thinking: same idea as the Python version — flipping every red
// node to blue costs allBlue = the sum of the subtree sizes of the
// red nodes, and leaves a valid (empty) red set. Keeping a connected
// red set instead saves the flip cost of its red nodes but pays the
// flip cost of its blue nodes. For a connected set whose highest node
// is u, that saving is size[u] with a + sign for red u and - for
// blue u, plus the savings of the best such sets in u's child
// subtrees (only the positive ones). I take the best saving over all
// u and subtract it from allBlue.
class Solution {
    fun minCost(n: Int, colors: String, edges: Array<IntArray>): Long {
        val adj = Array(n) { mutableListOf<Int>() }
        for (e in edges) {
            adj[e[0]].add(e[1])
            adj[e[1]].add(e[0])
        }
        val parent = IntArray(n) { -1 }
        val order = IntArray(n)
        var orderSize = 0
        val stack = ArrayDeque<Int>()
        stack.add(0)
        parent[0] = -2
        while (stack.isNotEmpty()) {
            val u = stack.removeLast()
            order[orderSize++] = u
            for (v in adj[u]) {
                if (v != parent[u]) {
                    parent[v] = u
                    stack.add(v)
                }
            }
        }
        val size = LongArray(n) { 1L }
        for (i in orderSize - 1 downTo 0) {
            val u = order[i]
            for (v in adj[u]) {
                if (v != parent[u]) size[u] += size[v]
            }
        }
        var allBlue = 0L
        for (u in 0 until n) if (colors[u] == 'R') allBlue += size[u]
        val dp = LongArray(n)
        var best = 0L
        for (i in orderSize - 1 downTo 0) {
            val u = order[i]
            var total = if (colors[u] == 'R') size[u] else -size[u]
            for (v in adj[u]) {
                if (v != parent[u] && dp[v] > 0) total += dp[v]
            }
            dp[u] = total
            if (total > best) best = total
        }
        return allBlue - best
    }
}
