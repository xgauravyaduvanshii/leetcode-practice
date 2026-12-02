# LeetCode 3558. Number of Ways to Assign Edge Weights I — Medium
# https://leetcode.com/problems/number-of-ways-to-assign-edge-weights-i/
# Submission 2207805602 — Accepted, Python3 (738/738)
#
# My thinking: only the edges on the path from the root to a
# deepest node matter, and every deepest node sits at the same
# depth d, so that path always has d edges. Each edge is 1 or 2,
# and the sum is odd exactly when an odd number of the edges are
# 1 — half of the 2^d assignments do that. So the answer is
# 2^(d-1) mod 1e9+7. I find d with a BFS from node 1.
from collections import deque
from typing import List


class Solution:
    def assignEdgeWeights(self, edges: List[List[int]]) -> int:
        n = len(edges) + 1
        adj = [[] for _ in range(n + 1)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        depth = [-1] * (n + 1)
        depth[1] = 0
        queue = deque([1])
        max_depth = 0
        while queue:
            u = queue.popleft()
            for v in adj[u]:
                if depth[v] == -1:
                    depth[v] = depth[u] + 1
                    max_depth = max(max_depth, depth[v])
                    queue.append(v)
        return pow(2, max_depth - 1, 10**9 + 7)
