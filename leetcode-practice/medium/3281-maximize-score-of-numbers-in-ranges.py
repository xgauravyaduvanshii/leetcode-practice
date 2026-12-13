# LeetCode 3281. Maximize Score of Numbers in Ranges — Medium
# https://leetcode.com/problems/maximize-score-of-numbers-in-ranges/
# Submission 2206972317 — Accepted, Python3

# My thinking:
# After sorting the starts, the score is monotone: if I can place all
# numbers with gaps of at least s, I can also do it for any smaller s.
# So I binary-search the largest feasible s, and for a given s I place
# greedily — each number goes to the earliest spot allowed, which is the
# larger of its interval start and the previous pick plus s. If any pick
# lands past its interval end, s is too big.

from typing import List


class Solution:
    def maxPossibleScore(self, start: List[int], d: int) -> int:
        start.sort()

        def feasible(s: int) -> bool:
            prev = start[0]
            for i in range(1, len(start)):
                cur = max(start[i], prev + s)
                if cur > start[i] + d:
                    return False
                prev = cur
            return True

        lo, hi = 0, 2 * 10 ** 9 + 1
        while lo + 1 < hi:
            mid = (lo + hi) // 2
            if feasible(mid):
                lo = mid
            else:
                hi = mid
        return lo
