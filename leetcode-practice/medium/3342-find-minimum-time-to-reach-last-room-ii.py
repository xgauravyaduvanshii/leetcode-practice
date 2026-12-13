# LeetCode 3342. Find Minimum Time to Reach Last Room II — Medium
# https://leetcode.com/problems/find-minimum-time-to-reach-last-room-ii/
# Submission 2207128716 — Accepted, Python3
#
# My thinking:
# Moving into a room costs one second, then two seconds, then one, and so
# on, alternating with every step, and I may also have to wait until the
# room opens. So the earliest I can enter a neighbour is the later of my
# current time and that room's opening time, plus the cost of this step.
# That cost depends on how many steps I have already taken, so the state
# has to remember the parity of the step count as well as the cell — a
# plain (row, column) distance is not enough. Waiting can never make me
# arrive earlier, so Dijkstra's algorithm over (row, column, parity)
# with a priority queue gives the earliest arrival at the last room.
# The grid is at most 750 by 750, so the search is small.

import heapq
from typing import List


class Solution:
    def minTimeToReach(self, moveTime: List[List[int]]) -> int:
        n = len(moveTime)
        m = len(moveTime[0])
        INF = 10 ** 18
        # dist[i][j][p]: earliest arrival at (i, j) having made p steps
        # modulo 2 so far (p == 0 means the next step costs 1 second).
        dist = [[[INF, INF] for _ in range(m)] for _ in range(n)]
        dist[0][0][0] = 0
        heap = [(0, 0, 0, 0)]
        while heap:
            d, i, j, p = heapq.heappop(heap)
            if d != dist[i][j][p]:
                continue
            if i == n - 1 and j == m - 1:
                return d
            cost = 1 if p == 0 else 2
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ni, nj = i + di, j + dj
                if 0 <= ni < n and 0 <= nj < m:
                    nd = max(d, moveTime[ni][nj]) + cost
                    if nd < dist[ni][nj][1 - p]:
                        dist[ni][nj][1 - p] = nd
                        heapq.heappush(heap, (nd, ni, nj, 1 - p))
        return min(dist[n - 1][m - 1])
