# LeetCode 3607. Power Grid Maintenance — Medium
# https://leetcode.com/problems/power-grid-maintenance/
# Submission 2207873281 — Accepted, Python3 (671/671)
#
# My thinking: connectivity never changes — taking a station
# offline does not split its grid — so I union all connections
# once and give every component a min-heap of its station ids,
# all initially online. Query [2, x] just marks x offline (the
# stale id stays in the heap). Query [1, x] answers x itself if
# x is online; otherwise I pop offline ids from the top of x's
# component heap until the smallest online station surfaces, or
# the heap empties and the answer is -1. Each station is pushed
# once and popped at most once, so the total heap work is
# O((c + q) log c). O(c + n + q) union-find work on top.
import heapq
from typing import List


class Solution:
    def processQueries(self, c: int, connections: List[List[int]], queries: List[List[int]]) -> List[int]:
        parent = list(range(c + 1))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v in connections:
            ru, rv = find(u), find(v)
            if ru != rv:
                parent[ru] = rv

        heaps = {}
        for x in range(1, c + 1):
            heaps.setdefault(find(x), []).append(x)
        for h in heaps.values():
            heapq.heapify(h)

        online = [True] * (c + 1)
        ans = []
        for typ, x in queries:
            if typ == 2:
                online[x] = False
                continue
            if online[x]:
                ans.append(x)
                continue
            h = heaps[find(x)]
            while h and not online[h[0]]:
                heapq.heappop(h)
            ans.append(h[0] if h else -1)
        return ans
