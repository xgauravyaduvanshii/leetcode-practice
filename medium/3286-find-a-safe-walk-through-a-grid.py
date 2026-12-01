# LeetCode 3286. Find a Safe Walk Through a Grid — Medium
# https://leetcode.com/problems/find-a-safe-walk-through-a-grid/
# Submission 2206977153 — Accepted, Python3

# My thinking:
# Every step into an unsafe cell costs exactly 1 health, so the walk
# that hurts least is the one whose cells add up to the smallest total
# damage. I run Dijkstra over the grid where entering a cell costs its
# grid value, starting from the top-left corner's own value. If the
# cheapest damage to the bottom-right corner is less than my health,
# I arrive alive; otherwise no walk survives.

import heapq
from typing import List


class Solution:
    def findSafeWalk(self, grid: List[List[int]], health: int) -> bool:
        m, n = len(grid), len(grid[0])
        INF = float("inf")
        dist = [[INF] * n for _ in range(m)]
        dist[0][0] = grid[0][0]
        pq = [(grid[0][0], 0, 0)]
        while pq:
            d, i, j = heapq.heappop(pq)
            if d != dist[i][j]:
                continue
            if i == m - 1 and j == n - 1:
                return d < health
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ni, nj = i + di, j + dj
                if 0 <= ni < m and 0 <= nj < n:
                    nd = d + grid[ni][nj]
                    if nd < dist[ni][nj] and nd < health:
                        dist[ni][nj] = nd
                        heapq.heappush(pq, (nd, ni, nj))
        return False
