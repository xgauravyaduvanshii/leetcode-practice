# LeetCode 3752. Lexicographically Smallest Negated Permutation that Sums to Target — Medium
# https://leetcode.com/problems/lexicographically-smallest-negated-permutation-that-sums-to-target/
# Submission 2208399787 — Accepted, Python3 (831/831)
#
# My thinking: flipping the sign of a value x changes the sum
# by -2x, so to reach the target I must pick a subset of
# 1..n whose values add up to (total - target) / 2, which
# needs that difference to be non-negative and even. I take
# the largest values first, because flipping a big value
# early keeps the small positions positive and the result
# lexicographically smallest, then I negate exactly the
# chosen values and sort.
from typing import List


class Solution:
    def lexSmallestNegatedPerm(self, n: int, target: int) -> List[int]:
        total = n * (n + 1) // 2
        diff = total - target
        if diff < 0 or diff % 2 == 1:
            return []
        need = diff // 2
        flipped = set()
        for x in range(n, 0, -1):
            if x <= need:
                flipped.add(x)
                need -= x
                if need == 0:
                    break
        if need != 0:
            return []
        result = [-i if i in flipped else i for i in range(1, n + 1)]
        result.sort()
        return result
