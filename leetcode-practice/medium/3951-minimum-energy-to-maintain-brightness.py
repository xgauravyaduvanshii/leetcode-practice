# LeetCode 3951. Minimum Energy to Maintain Brightness — Medium
# https://leetcode.com/problems/minimum-energy-to-maintain-brightness/
# Submission 2208920547 — Accepted, Python3 (658/658 testcases)
#
# My thinking: one bulb lights at most three positions (itself and
# its two neighbours), so reaching brightness needs at least
# ceil(brightness / 3) bulbs on at once, and that many always suffice
# — place them three apart and every position is lit. The same
# number of bulbs is needed at every active time unit, and bulbs can
# all be off when no interval is active, so the total energy is just
# that bulb count times the total active time. I merge the intervals
# (sorting by start and folding overlaps together) to get the total
# active time, then multiply.
from typing import List


class Solution:
    def minEnergy(self, n: int, brightness: int, intervals: List[List[int]]) -> int:
        bulbs = (brightness + 2) // 3

        intervals = sorted(intervals)
        active = 0
        cur_start, cur_end = intervals[0]
        for start, end in intervals[1:]:
            if start <= cur_end:
                cur_end = max(cur_end, end)
            else:
                active += cur_end - cur_start + 1
                cur_start, cur_end = start, end
        active += cur_end - cur_start + 1

        return bulbs * active
