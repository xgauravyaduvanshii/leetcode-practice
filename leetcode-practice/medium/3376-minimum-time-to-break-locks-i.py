# LeetCode 3376. Minimum Time to Break Locks I — Medium
# https://leetcode.com/problems/minimum-time-to-break-locks-i/
# Submission 2207263121 — Accepted, Python3 (764/764)

# My thinking:
# There are at most 8 locks, so I can simply try every order. Breaking
# a lock of strength s with the current factor x takes ceil(s / x)
# minutes, and after the break x grows by k. The total time of an order
# is the sum of those waits, and the answer is the smallest total over
# all permutations — trying them all is only 8! = 40320 orders.
import math
from itertools import permutations
from typing import List


class Solution:
    def findMinimumTime(self, strength: List[int], k: int) -> int:
        best = None
        for order in permutations(range(len(strength))):
            x = 1
            total = 0
            for i in order:
                # Minutes until the sword's energy reaches this lock.
                total += math.ceil(strength[i] / x)
                x += k
            if best is None or total < best:
                best = total
        return best
