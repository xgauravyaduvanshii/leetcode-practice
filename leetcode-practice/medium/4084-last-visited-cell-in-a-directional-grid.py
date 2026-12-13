# LeetCode 4084. Last Visited Cell in a Directional Grid — Medium
# https://leetcode.com/problems/last-visited-cell-in-a-directional-grid/
# Submission 2209458858 — Accepted, Python3
#
# My thinking: I just walk — from the current cell follow its
# direction; stop when the next cell is outside the grid or already
# visited, and return the cell I am standing on. The visited set
# guarantees the walk ends.
class Solution:
    def lastVisitedCell(self, grid: list[list[str]]) -> list[int]:
        m, n = len(grid), len(grid[0])
        dirs = {'L': (0, -1), 'R': (0, 1), 'U': (-1, 0), 'D': (1, 0)}
        seen = {(0, 0)}
        r = c = 0
        while True:
            dr, dc = dirs[grid[r][c]]
            nr, nc = r + dr, c + dc
            if not (0 <= nr < m and 0 <= nc < n) or (nr, nc) in seen:
                return [r, c]
            seen.add((nr, nc))
            r, c = nr, nc
