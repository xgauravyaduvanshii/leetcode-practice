# LeetCode 3112. Minimum Time to Visit Disappearing Nodes — Medium
# https://leetcode.com/problems/minimum-time-to-visit-disappearing-nodes/
# Submission 2206702771 — Accepted, Python3
#
# My thinking: Dijkstra, with one extra rule — a node can only be
# entered strictly before it disappears, so a relaxation to v is
# allowed only when the arrival time is < disappear[v]. The first
# time the heap pops a node is still its earliest arrival (edge
# weights are non-negative and the disappear rule only ever
# blocks relaxations), and nodes never reached in time stay -1.

import heapq
from typing import List


class Solution:
    def minimumTime(
        self, n: int, edges: List[List[int]], disappear: List[int]
    ) -> List[int]:
        adj = [[] for _ in range(n)]
        for u, v, length in edges:
            adj[u].append((v, length))
            adj[v].append((u, length))
        ans = [-1] * n
        ans[0] = 0
        pq = [(0, 0)]
        while pq:
            t, u = heapq.heappop(pq)
            if t != ans[u]:
                continue
            for v, length in adj[u]:
                nt = t + length
                if nt < disappear[v] and (ans[v] == -1 or nt < ans[v]):
                    ans[v] = nt
                    heapq.heappush(pq, (nt, v))
        return ans
