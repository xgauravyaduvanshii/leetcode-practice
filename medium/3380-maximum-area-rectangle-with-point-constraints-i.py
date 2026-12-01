# LeetCode 3380. Maximum Area Rectangle With Point Constraints I — Medium
# https://leetcode.com/problems/maximum-area-rectangle-with-point-constraints-i/
# Submission 2207269548 — Accepted, Python3 (1002/1002)

# My thinking:
# There are at most 10 points, so I can simply try every rectangle.
# An axis-aligned rectangle is fixed by two x-coordinates and two
# y-coordinates, and it only counts when all four corners are among
# the given points. It is valid only when no other point lies inside
# it or on its border — corners included, every other point must sit
# strictly outside the x-range or the y-range. I keep the largest
# area over all valid rectangles, or -1 when there is none.
from typing import List


class Solution:
    def maxRectangleArea(self, points: List[List[int]]) -> int:
        pts = {(x, y) for x, y in points}
        xs = sorted({x for x, _ in points})
        ys = sorted({y for _, y in points})
        best = -1
        for i in range(len(xs)):
            for j in range(i + 1, len(xs)):
                x1, x2 = xs[i], xs[j]
                for p in range(len(ys)):
                    for q in range(p + 1, len(ys)):
                        y1, y2 = ys[p], ys[q]
                        if (x1, y1) not in pts or (x1, y2) not in pts:
                            continue
                        if (x2, y1) not in pts or (x2, y2) not in pts:
                            continue
                        # No other point may lie inside or on the border.
                        ok = True
                        for x, y in points:
                            if x1 <= x <= x2 and y1 <= y <= y2:
                                if (x, y) not in ((x1, y1), (x1, y2), (x2, y1), (x2, y2)):
                                    ok = False
                                    break
                        if ok:
                            best = max(best, (x2 - x1) * (y2 - y1))
        return best
