# LeetCode 3899. Angles of a Triangle — Medium
# https://leetcode.com/problems/angles-of-a-triangle/
# Submission 2208882653 — Accepted, Python3 (918/918 testcases)
#
# My thinking: first I sort the sides, so the triangle inequality
# only needs one check — the two shorter sides added together must
# beat the longest side, otherwise no triangle with positive area
# exists and the answer is empty. When a triangle does exist, each
# angle comes from the law of cosines: the angle opposite a side uses
# the other two sides, cos(angle) = (b^2 + c^2 - a^2) / (2bc). I
# clamp that cosine into [-1, 1] so floating-point rounding near a
# right angle can never push acos out of range, convert each angle to
# degrees, and sort the three angles ascending before returning them.
import math


class Solution:
    def internalAngles(self, sides: list[int]) -> list[float]:
        a, b, c = sorted(sides)
        if a + b <= c:
            return []

        def angle(opposite, s1, s2):
            cos_value = (s1 * s1 + s2 * s2 - opposite * opposite) / (2 * s1 * s2)
            cos_value = max(-1.0, min(1.0, cos_value))
            return math.degrees(math.acos(cos_value))

        return sorted([angle(a, b, c), angle(b, a, c), angle(c, a, b)])
