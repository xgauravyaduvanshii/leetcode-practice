# LeetCode 4108. Minimum Cost to Make Red Nodes Connected — Medium
# https://leetcode.com/problems/minimum-cost-to-make-red-nodes-connected/
# Submission 2209501504 — Accepted, Python3
#
# My thinking: flipping every red node to blue costs all_blue = the
# sum of the subtree sizes of the red nodes, and leaves a valid
# (empty) red set. Keeping a connected red set instead saves the flip
# cost of its red nodes but pays the flip cost of its blue nodes. For
# a connected set whose highest node is u, that saving is size[u]
# with a + sign for red u and - for blue u, plus the savings of the
# best such sets in u's child subtrees (only the positive ones). I
# take the best saving over all u and subtract it from all_blue.
class Solution:
    def minCost(self, n: int, colors: str, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        parent = [-1] * n
        order = []
        stack = [0]
        parent[0] = -2
        while stack:
            u = stack.pop()
            order.append(u)
            for v in adj[u]:
                if v != parent[u]:
                    parent[v] = u
                    stack.append(v)
        size = [1] * n
        for u in reversed(order):
            for v in adj[u]:
                if v != parent[u]:
                    size[u] += size[v]
        all_blue = sum(size[u] for u in range(n) if colors[u] == 'R')
        dp = [0] * n
        best = 0
        for u in reversed(order):
            w = size[u] if colors[u] == 'R' else -size[u]
            total = w
            for v in adj[u]:
                if v != parent[u] and dp[v] > 0:
                    total += dp[v]
            dp[u] = total
            if total > best:
                best = total
        return all_blue - best
