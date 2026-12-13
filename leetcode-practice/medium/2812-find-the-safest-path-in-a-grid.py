# LeetCode 2812. Find the Safest Path in a Grid — Medium
# https://leetcode.com/problems/find-the-safest-path-in-a-grid/
# Submission 2205312540 — Accepted, Python3
#
# My thinking: first, a multi-source BFS from every thief
# gives each cell's distance to the nearest thief. Then the
# best path is a widest path: a max-heap Dijkstra where a
# cell's value is the minimum of its own distance and the
# best value reaching it. The value that reaches the
# bottom-right corner is the maximum safeness factor.
from collections import deque
import heapq


class Solution:
    def maximumSafenessFactor(self, grid: list[list[int]]) -> int:
        n = len(grid)
        dist = [[-1] * n for _ in range(n)]
        q = deque()
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    dist[r][c] = 0
                    q.append((r, c))
        while q:
            r, c = q.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and dist[nr][nc] == -1:
                    dist[nr][nc] = dist[r][c] + 1
                    q.append((nr, nc))
        best = [[-1] * n for _ in range(n)]
        best[0][0] = dist[0][0]
        heap = [(-dist[0][0], 0, 0)]
        while heap:
            neg, r, c = heapq.heappop(heap)
            val = -neg
            if (r, c) == (n - 1, n - 1):
                return val
            if val < best[r][c]:
                continue
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n:
                    nv = min(val, dist[nr][nc])
                    if nv > best[nr][nc]:
                        best[nr][nc] = nv
                        heapq.heappush(heap, (-nv, nr, nc))
        return best[n - 1][n - 1]
