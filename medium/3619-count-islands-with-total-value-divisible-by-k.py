# LeetCode 3619. Count Islands With Total Value Divisible by K — Medium
# https://leetcode.com/problems/count-islands-with-total-value-divisible-by-k/
# Submission 2207977686 — Accepted, Python3 (670/670)
#
# My thinking: an island is a 4-directionally connected group
# of positive cells, so I scan the grid and flood-fill every
# unvisited positive cell with an iterative stack, zeroing each
# cell as I visit it so it is never counted twice. I add each
# cell's value into the island's total as I go (a 64-bit total
# in languages that need one; Python ints are unbounded), then
# count the island when total % k == 0. The stack avoids
# recursion depth limits on the up-to-1e5-cell grid. O(m * n)
# time, O(m * n) space in the worst case for the stack.
class Solution:
    def countIslands(self, grid: list[list[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] <= 0:
                    continue
                total = grid[r][c]
                grid[r][c] = 0
                stack = [(r, c)]
                while stack:
                    x, y = stack.pop()
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] > 0:
                            total += grid[nx][ny]
                            grid[nx][ny] = 0
                            stack.append((nx, ny))
                if total % k == 0:
                    ans += 1
        return ans
