# LeetCode 3453. Separate Squares I — Medium
# https://leetcode.com/problems/separate-squares-i/
# Submission 2207403929 — Accepted, Python3

# My thinking:
# The area below a horizontal line at height y grows monotonically
# with y — each square contributes l * clamp(y - y_i, 0, l_i) — so the
# line that splits the total area in half is a binary-search target.
# The total area is the sum of l_i^2, and I search for the y where the
# area below it equals half of that total. Sixty iterations shrink a
# 2e9-wide interval far below the 1e-5 tolerance the problem allows,
# and the returned y is the smallest one achieving the split, since
# the area below is continuous and strictly increasing wherever any
# square is being cut.

from typing import List


class Solution:
    def separateSquares(self, squares: List[List[int]]) -> float:
        total = sum(l * l for _, _, l in squares)
        half = total / 2.0
        lo, hi = 0.0, 2e9
        for _ in range(60):
            mid = (lo + hi) / 2.0
            below = 0.0
            for _, y, l in squares:
                if mid > y:
                    below += l * min(mid - y, l)
            if below < half:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2.0
