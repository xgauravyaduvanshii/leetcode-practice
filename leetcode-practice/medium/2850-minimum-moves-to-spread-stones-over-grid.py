# LeetCode 2850. Minimum Moves to Spread Stones Over Grid — Medium
# https://leetcode.com/problems/minimum-moves-to-spread-stones-over-grid/
# Submission 2205358271 — Accepted, Python3
#
# My thinking: cells with more than one stone hold extras
# and empty cells each need one stone; the counts match
# because the grid holds exactly 9 stones. A stone moves
# along shortest paths, so the cost of sending one extra
# stone to one empty cell is their Manhattan distance.
# Trying every pairing of extras to empty cells (at most
# 8! pairings) and keeping the cheapest total is optimal.
import itertools


class Solution:
    def minimumMoves(self, grid: list[list[int]]) -> int:
        extras = []
        zeros = []
        for r in range(3):
            for c in range(3):
                if grid[r][c] > 1:
                    extras.extend([(r, c)] * (grid[r][c] - 1))
                elif grid[r][c] == 0:
                    zeros.append((r, c))
        best = 10 ** 9
        for perm in itertools.permutations(zeros):
            cost = sum(abs(er - zr) + abs(ec - zc)
                       for (er, ec), (zr, zc) in zip(extras, perm))
            best = min(best, cost)
        return best
