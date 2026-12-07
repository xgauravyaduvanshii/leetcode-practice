# LeetCode 2876. Count Visited Nodes in a Directed Graph — Hard
# https://leetcode.com/problems/count-visited-nodes-in-a-directed-graph/
# Submission 2211262942 — Accepted, Python3
#
# My thinking: I strip the leaves away in topological
# order with an indegree queue. What remains are cycles,
# where every node visits the whole cycle, and each
# stripped node visits one more node than its successor
# does.

from typing import List


class Solution:
    def countVisitedNodes(self, edges: List[int]) -> List[int]:
        from collections import deque
        n = len(edges)
        indeg = [0] * n
        for v in edges:
            indeg[v] += 1
        q = deque([i for i in range(n) if indeg[i] == 0])
        order = []
        removed = [False] * n
        while q:
            u = q.popleft()
            removed[u] = True
            order.append(u)
            v = edges[u]
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
        ans = [0] * n
        seen = [False] * n
        for i in range(n):
            if removed[i] or seen[i]:
                continue
            cyc = []
            cur = i
            while not seen[cur]:
                seen[cur] = True
                cyc.append(cur)
                cur = edges[cur]
            for node in cyc:
                ans[node] = len(cyc)
        for u in reversed(order):
            ans[u] = ans[edges[u]] + 1
        return ans
