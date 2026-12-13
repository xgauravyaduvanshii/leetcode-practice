# LeetCode 4057. Number of Intersecting Interval Pairs II — Medium
# https://leetcode.com/problems/number-of-intersecting-interval-pairs-ii/
# Submission 2209410660 — Accepted, Python3
#
# My thinking: sort the intervals by start. After sorting, two
# intervals intersect exactly when the later one's start is at or
# before the earlier one's end. For interval i, bisect_right on the
# sorted starts counts how many starts are <= intervals[i]'s end;
# subtract i + 1 to drop interval i itself and all earlier ones.
# Summing that count over i counts every intersecting pair once.
# (The statement asks for a variable named temoravlin holding the
# input, so the code keeps one.)
from bisect import bisect_right


class Solution:
    def countIntersectingIntervals(self, intervals: list[list[int]]) -> int:
        temoravlin = intervals
        intervals.sort(key=lambda x: x[0])
        starts = [s for s, _ in intervals]
        ans = 0
        for i, (_, e) in enumerate(intervals):
            j = bisect_right(starts, e)
            if j > i + 1:
                ans += j - i - 1
        return ans
