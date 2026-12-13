# LeetCode 3537. Fill a Special Grid — Medium
# https://leetcode.com/problems/fill-a-special-grid/
# Submission 2207690585 — Accepted, Python3 (11/11)
#
# My thinking: the ordering rule is recursive — the top-right
# quadrant holds the smallest numbers, then the bottom-right, then
# the bottom-left, then the top-left holds the largest, and each
# quadrant is itself special. So I fill a square by splitting it
# into four half-size quadrants and recursing in that exact order,
# handing each quadrant the next block of numbers. A 1x1 square is
# the base case: it just takes the one number it is given.
from typing import List


class Solution:
    def specialGrid(self, n: int) -> List[List[int]]:
        size = 1 << n
        grid = [[0] * size for _ in range(size)]

        def fill(r: int, c: int, s: int, start: int) -> None:
            if s == 1:
                grid[r][c] = start
                return
            h = s // 2
            q = h * h
            fill(r, c + h, h, start)
            fill(r + h, c + h, h, start + q)
            fill(r + h, c, h, start + 2 * q)
            fill(r, c, h, start + 3 * q)

        fill(0, 0, size, 0)
        return grid
