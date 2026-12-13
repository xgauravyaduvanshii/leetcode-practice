# LeetCode 3143. Maximum Points Inside the Square — Medium
# https://leetcode.com/problems/maximum-points-inside-the-square/
# Submission 2206731101 — Accepted, Python3
#
# My thinking: a square is fixed by its half-side d = max(|x|,
# |y|) of its farthest point, so sort points by that distance and
# grow the square layer by layer. A layer is usable only if its
# tags are all distinct and none appeared in an earlier layer —
# the first layer that breaks either rule ends the growth, since
# any larger square would contain the same conflict. The count
# of all points in the accepted layers is the answer.

from typing import List


class Solution:
    def maxPointsInsideSquare(
        self, points: List[List[int]], s: str
    ) -> int:
        order = sorted(
            range(len(points)),
            key=lambda i: max(abs(points[i][0]), abs(points[i][1])),
        )
        seen = set()
        ans = 0
        i = 0
        n = len(order)
        while i < n:
            d = max(abs(points[order[i]][0]), abs(points[order[i]][1]))
            j = i
            tags = []
            while j < n and max(
                abs(points[order[j]][0]), abs(points[order[j]][1])
            ) == d:
                tags.append(s[order[j]])
                j += 1
            if len(set(tags)) != len(tags) or any(t in seen for t in tags):
                break
            seen.update(tags)
            ans += len(tags)
            i = j
        return ans
