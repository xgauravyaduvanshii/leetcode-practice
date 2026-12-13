# LeetCode 3394. Check if Grid can be Cut into Sections — Medium
# https://leetcode.com/problems/check-if-grid-can-be-cut-into-sections/
# Submission 2207290994 — Accepted, Python3
#
# My thinking: a horizontal cut is a y-line that no rectangle crosses, and
# a vertical cut is an x-line. I sort the rectangles by their y-intervals,
# merge the ones that overlap, and count the gaps between merged groups —
# each gap is a place a horizontal cut can go. Two gaps mean three groups,
# which is exactly two horizontal cuts with a rectangle in each section.
# I do the same for the x-intervals; either direction working is enough.
# Touching edges still leave a cut: if one rectangle ends at y=2 and the
# next starts at y=2, the line y=2 cuts between them.

from typing import List


class Solution:
    def checkValidCuts(self, n: int, rectangles: List[List[int]]) -> bool:
        def can_cut(intervals):
            # True when the intervals split into at least 3 groups, i.e.
            # there are at least two cut lines between them.
            intervals.sort()
            groups = 1
            end = intervals[0][1]
            for s, e in intervals[1:]:
                if s >= end:
                    groups += 1
                    if groups >= 3:
                        return True
                end = max(end, e)
            return False

        xs = [[r[0], r[2]] for r in rectangles]
        ys = [[r[1], r[3]] for r in rectangles]
        return can_cut(xs) or can_cut(ys)
