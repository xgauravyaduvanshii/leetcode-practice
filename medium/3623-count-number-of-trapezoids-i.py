# LeetCode 3623. Count Number of Trapezoids I — Medium
# https://leetcode.com/problems/count-number-of-trapezoids-i/
# Submission 2207980650 — Accepted, Python3 (555/555)
#
# My thinking: a horizontal trapezoid needs two points on one
# horizontal line and two on another, so I group the points by
# their y-coordinate. A level with c points contributes
# C(c, 2) pairs, and any pair from one level combined with any
# pair from a different level gives one trapezoid (the two
# horizontal sides are at different heights, so the four points
# are always distinct and form a valid trapezoid). Summing over
# unordered pairs of levels: if S is the sum of the per-level
# pair counts and Q the sum of their squares, the answer is
# (S^2 - Q) / 2. Everything is done modulo 1_000_000_007,
# using the modular inverse of 2 for the halving. O(n) time
# after the grouping, O(n) space.
class Solution:
    def countTrapezoids(self, points: list[list[int]]) -> int:
        MOD = 1_000_000_007
        by_y: dict[int, int] = {}
        for _, y in points:
            by_y[y] = by_y.get(y, 0) + 1
        total_pairs = 0
        sum_sq = 0
        for c in by_y.values():
            pairs = c * (c - 1) // 2 % MOD
            total_pairs = (total_pairs + pairs) % MOD
            sum_sq = (sum_sq + pairs * pairs) % MOD
        return (total_pairs * total_pairs - sum_sq) * pow(2, MOD - 2, MOD) % MOD
