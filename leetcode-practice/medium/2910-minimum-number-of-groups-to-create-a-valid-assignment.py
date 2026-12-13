# LeetCode 2910. Minimum Number of Groups to Create a Valid Assignment — Medium
# https://leetcode.com/problems/minimum-number-of-groups-to-create-a-valid-assignment/
# Submission 2206007147 — Accepted, Python3
#
# My thinking: in a valid assignment every group has size x or
# x + 1 for one shared x, so I try every x from 1 up to the
# smallest frequency. For a value appearing f times, f = a * (x+1)
# + b needs a groups, or a + 1 groups when the leftover b can be
# spread as b extra balls over a groups (x - b <= a); otherwise
# that x cannot work at all. I keep the smallest total that works
# for every frequency.
from collections import Counter
from typing import List


class Solution:
    def minGroupsForValidAssignment(self, balls: List[int]) -> int:
        freqs = list(Counter(balls).values())
        min_f = min(freqs)
        ans = float('inf')
        for x in range(1, min_f + 1):
            total = 0
            ok = True
            for f in freqs:
                a, b = divmod(f, x + 1)
                if b == 0:
                    total += a
                elif x - b <= a:
                    total += a + 1
                else:
                    ok = False
                    break
            if ok:
                ans = min(ans, total)
        return ans
