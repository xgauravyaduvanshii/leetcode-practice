# LeetCode 3025. Find the Number of Ways to Place People I — Medium
# https://leetcode.com/problems/find-the-number-of-ways-to-place-people-i/
# Submission 2206376123 — Accepted, Python3
#
# My thinking: A must sit up and to the left of B, so A.x <= B.x and
# A.y >= B.y, and the rectangle they span (borders included) must hold
# no third point. With at most 50 points I can simply try every
# ordered pair and scan the rest of the points for one inside the
# rectangle.

from typing import List


class Solution:
    def numberOfPairs(self, points: List[List[int]]) -> int:
        n = len(points)
        ans = 0
        for a in range(n):
            ax, ay = points[a]
            for b in range(n):
                if a == b:
                    continue
                bx, by = points[b]
                if ax > bx or ay < by:
                    continue
                if all(
                    not (ax <= points[c][0] <= bx and by <= points[c][1] <= ay)
                    for c in range(n)
                    if c != a and c != b
                ):
                    ans += 1
        return ans
