# LeetCode 3015. Count the Number of Houses at a Certain Distance I — Medium
# https://leetcode.com/problems/count-the-number-of-houses-at-a-certain-distance-i/
# Submission 2206359501 — Accepted, Python3
#
# My thinking: with n at most 100 I can just measure every ordered
# pair of distinct houses directly. Walking along the street gives
# |i - j|; the shortcut edge can be used either way round, so the
# distance through it is |i - x| + 1 + |y - j| or
# |i - y| + 1 + |x - j|; the true distance is the smallest of the
# three, and I tally how many ordered pairs land at each distance.

from typing import List


class Solution:
    def countOfPairs(self, n: int, x: int, y: int) -> List[int]:
        res = [0] * n
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                if i == j:
                    continue
                d = min(
                    abs(i - j),
                    abs(i - x) + 1 + abs(y - j),
                    abs(i - y) + 1 + abs(x - j),
                )
                res[d - 1] += 1
        return res
