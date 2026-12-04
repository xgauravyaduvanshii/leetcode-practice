# LeetCode 3964. Minimum Lights to Illuminate a Road — Medium
# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
# Submission 2208990620 — Accepted, Python3 (999/999 testcases)
#
# My thinking: a difference array marks every position already lit
# by a working bulb, so one prefix pass tells me which positions
# are still dark. I then walk left to right; at the first dark
# position i I install a bulb as far right as I can while still
# covering i, which is position i + 1 (it lights i - 1 through
# i + 2), and I skip past everything that bulb lights. Placing
# each bulb as far right as possible never hurts, because any bulb
# covering i reaches no further right, so this greedy walk uses
# the fewest bulbs.
from typing import List


class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v:
                diff[max(0, i - v)] += 1
                if i + v + 1 < n:
                    diff[i + v + 1] -= 1
        visible = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            visible[i] = cur > 0
        ans = 0
        i = 0
        while i < n:
            if visible[i]:
                i += 1
            else:
                ans += 1
                j = min(i + 1, n - 1)
                for k in range(max(0, j - 1), min(n, j + 2)):
                    visible[k] = True
                i = j + 2
        return ans
