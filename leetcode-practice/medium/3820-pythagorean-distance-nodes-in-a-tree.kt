// LeetCode 3820. Pythagorean Distance Nodes in a Tree — Medium
// https://leetcode.com/problems/pythagorean-distance-nodes-in-a-tree/
// Submission 2208581699 — Accepted, Kotlin (1014/1014)
//
// My thinking: a node's three distances to x, y and z are all I need,
// so I run one BFS from each of the three targets — three BFS passes
// give every node's distances to all three. For each node I sort its
// three distances and check a^2 + b^2 == c^2; sorting handles the fact
// that any of the three could be the hypotenuse. Counting the nodes
// that pass gives the answer, in O(n) total.
class Solution {
    fun specialNodes(n: Int, edges: Array<IntArray>, x: Int, y: Int, z: Int): Int {
        val adj = Array(n) { mutableListOf<Int>() }
        for (e in edges) {
            adj[e[0]].add(e[1])
            adj[e[1]].add(e[0])
        }
        fun bfs(src: Int): IntArray {
            val dist = IntArray(n) { -1 }
            dist[src] = 0
            val dq: ArrayDeque<Int> = ArrayDeque()
            dq.add(src)
            while (dq.isNotEmpty()) {
                val u = dq.removeFirst()
                for (w in adj[u]) {
                    if (dist[w] == -1) {
                        dist[w] = dist[u] + 1
                        dq.add(w)
                    }
                }
            }
            return dist
        }
        val dx = bfs(x)
        val dy = bfs(y)
        val dz = bfs(z)
        var ans = 0
        for (u in 0 until n) {
            val (a, b, c) = listOf(dx[u], dy[u], dz[u]).sorted()
            if (a * a + b * b == c * c) ans++
        }
        return ans
    }
}
