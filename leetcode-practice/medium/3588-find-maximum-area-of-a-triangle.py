# LeetCode 3588. Find Maximum Area of a Triangle — Medium
# https://leetcode.com/problems/find-maximum-area-of-a-triangle/
# Submission 2207844648 — Accepted, Python3 (906/906)
#
# My thinking: a valid triangle needs a side parallel to an axis,
# so its base is either horizontal (two points sharing a y) or
# vertical (two points sharing an x). For a horizontal base at
# height y, the longest base in that row is max x - min x, and the
# tallest third point is the point farthest from that row, which
# is one of the global y extremes — so the height is
# max(y - min_y, max_y - y). The same holds with x and y swapped
# for vertical bases. I group points by y and by x, and for each
# group take base * height; twice the area is base * height, and
# the answer is the largest of those, or -1 when every group has
# zero base (for example all points collinear). O(n) time, O(n) space.
from collections import defaultdict
from typing import List


class Solution:
    def maxArea(self, coords: List[List[int]]) -> int:
        xs = [p[0] for p in coords]
        ys = [p[1] for p in coords]
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)
        by_y = defaultdict(list)  # y -> x's of points on that row
        by_x = defaultdict(list)  # x -> y's of points on that column
        for x, y in coords:
            by_y[y].append(x)
            by_x[x].append(y)
        best = 0
        for y, row_xs in by_y.items():
            base = max(row_xs) - min(row_xs)
            if base:
                height = max(y - min_y, max_y - y)
                best = max(best, base * height)
        for x, col_ys in by_x.items():
            base = max(col_ys) - min(col_ys)
            if base:
                height = max(x - min_x, max_x - x)
                best = max(best, base * height)
        return best if best else -1
