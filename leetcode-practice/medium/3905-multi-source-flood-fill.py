# LeetCode 3905. Multi Source Flood Fill — Medium
# https://leetcode.com/problems/multi-source-flood-fill/
# Submission 2208889646 — Accepted, Python3 (530/530 testcases)
#
# My thinking: every source spreads its colour one cell per time
# step, so this is a multi-source breadth-first search done level
# by level. I start with all the source cells in one frontier (a
# cell listed twice keeps its largest colour and is queued once),
# then each round I look at every uncoloured neighbour of the
# current frontier and record the best colour reaching it — if
# several colours arrive in the same round the largest one wins.
# A cell is coloured the first round any colour reaches it, which
# is its earliest arrival time, so once coloured it never changes.
# Each cell is processed once, O(n * m) time.
class Solution:
    def colorGrid(self, n: int, m: int, sources: list[list[int]]) -> list[list[int]]:
        grid = [[0] * m for _ in range(n)]
        seen = set()
        frontier = []
        for r, c, color in sources:
            if color > grid[r][c]:
                grid[r][c] = color
            if (r, c) not in seen:
                seen.add((r, c))
                frontier.append((r, c))
        while frontier:
            nxt = {}
            for r, c in frontier:
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] == 0:
                        if grid[r][c] > nxt.get((nr, nc), 0):
                            nxt[(nr, nc)] = grid[r][c]
            frontier = []
            for (r, c), color in nxt.items():
                grid[r][c] = color
                frontier.append((r, c))
        return grid
