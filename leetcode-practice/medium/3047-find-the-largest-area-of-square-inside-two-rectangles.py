# LeetCode 3047. Find the Largest Area of Square Inside Two Rectangles — Medium
# https://leetcode.com/problems/find-the-largest-area-of-square-inside-two-rectangles/
# Submission 2206400661 — Accepted, Python3
#
# My thinking: any square must sit inside the overlap of some pair
# of rectangles, so I try every pair. The overlap is itself a
# rectangle: its width is the smaller right edge minus the larger
# left edge, its height the same vertically, and it only counts when
# both are positive. The biggest square that fits has side equal to
# the smaller of the two, so I keep the largest side squared.

from typing import List


class Solution:
    def largestSquareArea(self, bottomLeft: List[List[int]], topRight: List[List[int]]) -> int:
        n = len(bottomLeft)
        best = 0
        for i in range(n):
            for j in range(i + 1, n):
                w = min(topRight[i][0], topRight[j][0]) - max(bottomLeft[i][0], bottomLeft[j][0])
                h = min(topRight[i][1], topRight[j][1]) - max(bottomLeft[i][1], bottomLeft[j][1])
                if w > 0 and h > 0:
                    best = max(best, min(w, h) ** 2)
        return best
