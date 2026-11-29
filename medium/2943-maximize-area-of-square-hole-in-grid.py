# LeetCode 2943. Maximize Area of Square Hole in Grid — Medium
# https://leetcode.com/problems/maximize-area-of-square-hole-in-grid/
# Submission 2206048586 — Accepted, Python3
#
# My thinking: removing a run of consecutive horizontal bars opens
# a gap one cell taller than the run, and the same holds vertically.
# So I sort each bar list, find its longest run of consecutive
# numbers, add one for the gap size, and the biggest square I can
# cut out is limited by the smaller of the two sides — squared.
from typing import List


class Solution:
    def maximizeSquareHoleArea(self, n: int, m: int, hBars: List[int], vBars: List[int]) -> int:
        def longest_run(bars):
            bars = sorted(bars)
            best = cur = 1
            for i in range(1, len(bars)):
                if bars[i] == bars[i - 1] + 1:
                    cur += 1
                else:
                    cur = 1
                best = max(best, cur)
            return best
        side = min(longest_run(hBars) + 1, longest_run(vBars) + 1)
        return side * side
