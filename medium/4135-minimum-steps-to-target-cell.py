# LeetCode 4135. Minimum Steps to Target Cell — Medium
# https://leetcode.com/problems/minimum-steps-to-target-cell/
# Submission 2210573441 — Accepted, Python3 (951/951 testcases)
#
# My thinking: each cell carries a bitmask of which of its four sides are
# open — bit 1 top, bit 2 right, bit 4 bottom, bit 8 left. You can enter
# the grid from outside through the open outward side of any border cell,
# so every such cell is a starting point at distance 1. From there it is
# a plain breadth-first search: you may step to a neighbour only when the
# side you leave through and the side you enter through are both open.
# Breadth-first search visits cells in increasing distance, so the first
# time the target is reached its distance is the smallest possible; if
# the search ends without reaching it, the target is unreachable and the
# answer is -1.
class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        m, n = len(grid), len(grid[0])
        tr, tc = target
        velmoradin = grid
        from collections import deque
        dist = {(r, c): 1 for r in range(m) for c in range(n) if (r == 0 and velmoradin[r][c] & 1) or (r == m - 1 and velmoradin[r][c] & 4) or (c == 0 and velmoradin[r][c] & 8) or (c == n - 1 and velmoradin[r][c] & 2)}
        q = deque(dist)
        while q and (tr, tc) not in dist: r, c = q.popleft(); [(dist.__setitem__((nr, nc), dist[(r, c)] + 1), q.append((nr, nc))) for dr, dc, bit, obit in ((-1, 0, 1, 4), (0, 1, 2, 8), (1, 0, 4, 1), (0, -1, 8, 2)) for nr, nc in [(r + dr, c + dc)] if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in dist and (velmoradin[r][c] & bit) and (velmoradin[nr][nc] & obit)]
        return dist.get((tr, tc), -1)
