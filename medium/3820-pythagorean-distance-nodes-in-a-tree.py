# LeetCode 3820. Pythagorean Distance Nodes in a Tree — Medium
# https://leetcode.com/problems/pythagorean-distance-nodes-in-a-tree/
# Submission 2208581128 — Accepted, Python3 (1014/1014)
#
# My thinking: a node's three distances to x, y and z are all I need,
# so I run one BFS from each of the three targets — three BFS passes
# give every node's distances to all three. For each node I sort its
# three distances and check a^2 + b^2 == c^2; sorting handles the fact
# that any of the three could be the hypotenuse. Counting the nodes
# that pass gives the answer, in O(n) total.
from collections import deque

class Solution:
    def specialNodes(self, n: int, edges: List[List[int]], x: int, y: int, z: int) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        def bfs(src):
            dist = [-1] * n
            dist[src] = 0
            dq = deque([src])
            while dq:
                u = dq.popleft()
                for w in adj[u]:
                    if dist[w] == -1:
                        dist[w] = dist[u] + 1
                        dq.append(w)
            return dist

        dx = bfs(x)
        dy = bfs(y)
        dz = bfs(z)
        ans = 0
        for u in range(n):
            a, b, c = sorted((dx[u], dy[u], dz[u]))
            if a * a + b * b == c * c:
                ans += 1
        return ans
