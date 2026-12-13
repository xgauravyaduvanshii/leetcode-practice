# LeetCode 3296. Minimum Number of Seconds to Make Mountain Height Zero — Medium
# https://leetcode.com/problems/minimum-number-of-seconds-to-make-mountain-height-zero/
# Submission 2207078012 — Accepted, Python3

# My thinking:
# The total height a worker can reduce in T seconds grows with T, so the
# answer is monotone and I binary-search the smallest feasible T. For a
# worker with base time t, x units cost t*x*(x+1)/2 seconds, which inverts
# to x = floor((sqrt(1 + 8*T/t) - 1) / 2); I sum x over all workers and
# check whether it reaches the mountain height.

import math
from typing import List


class Solution:
    def minNumberOfSeconds(self, mountainHeight: int, workerTimes: List[int]) -> int:
        def can(t: int) -> bool:
            total = 0
            for w in workerTimes:
                x = (math.isqrt(1 + 8 * t // w) - 1) // 2
                total += x
                if total >= mountainHeight:
                    return True
            return total >= mountainHeight

        lo, hi = 0, mountainHeight * (mountainHeight + 1) // 2 * min(workerTimes)
        while lo < hi:
            mid = (lo + hi) // 2
            if can(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
