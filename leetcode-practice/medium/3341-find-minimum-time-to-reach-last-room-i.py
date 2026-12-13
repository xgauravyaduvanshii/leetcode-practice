# LeetCode 3341. Find Minimum Time to Reach Last Room I — Medium
# https://leetcode.com/problems/find-minimum-time-to-reach-last-room-i/
# Submission 2207125805 — Accepted, Python3

# My thinking:
# Moving into a room costs one second, but I may have to wait until the
# room opens, so the earliest I can enter a neighbour is the later of
# my current time and that room's opening time, plus one. That cost only
# depends on the time I arrive, never on how I got there, so Dijkstra's
# algorithm over the grid with a priority queue gives the earliest
# arrival at the last room. The grid is at most 50 by 50, so the search
# is tiny.

import heapq
from typing import List


class Solution:
    def minTimeToReach(self, moveTime: List[List[int]]) -> int:
        n = len(moveTime)
        m = len(moveTime[0])
        INF = 10 ** 18
        dist = [[INF] * m for _ in range(n)]
        dist[0][0] = 0
        heap = [(0, 0, 0)]
        while heap:
            d, i, j = heapq.heappop(heap)
            if d != dist[i][j]:
                continue
            if i == n - 1 and j == m - 1:
                return d
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ni, nj = i + di, j + dj
                if 0 <= ni < n and 0 <= nj < m:
                    nd = max(d, moveTime[ni][nj]) + 1
                    if nd < dist[ni][nj]:
                        dist[ni][nj] = nd
                        heapq.heappush(heap, (nd, ni, nj))
        return dist[n - 1][m - 1]
