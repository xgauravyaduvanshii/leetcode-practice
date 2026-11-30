# LeetCode 3111. Minimum Rectangles to Cover Points — Medium
# https://leetcode.com/problems/minimum-rectangles-to-cover-points/
# Submission 2206699902 — Accepted, Python3
#
# My thinking: only the x-coordinates matter — a rectangle of
# width w covers every point whose x lies in [x, x + w]. Sort the
# x values and greedily take the leftmost uncovered point as the
# left edge of the next rectangle; it covers as far right as any
# rectangle starting there can, so no solution can cover those
# points with fewer rectangles.

from typing import List


class Solution:
    def minRectanglesToCoverPoints(
        self, points: List[List[int]], w: int
    ) -> int:
        xs = sorted(p[0] for p in points)
        ans = 0
        i = 0
        n = len(xs)
        while i < n:
            ans += 1
            limit = xs[i] + w
            i += 1
            while i < n and xs[i] <= limit:
                i += 1
        return ans
