# LeetCode 2391. Minimum Amount of Time to Collect Garbage — Medium
# https://leetcode.com/problems/minimum-amount-of-time-to-collect-garbage/
# Submission 2211412404 — Accepted, Python3
#
# My thinking: each truck's time is the garbage it collects
# plus travel only as far as the last house holding its type.
# Prefix sums over the travel times give that travel in O(1).

from typing import List


class Solution:
    def garbageCollection(self, garbage: List[str], travel: List[int]) -> int:
        total = 0
        last_metal = last_paper = last_glass = -1
        for i, house in enumerate(garbage):
            total += len(house)
            if "M" in house:
                last_metal = i
            if "P" in house:
                last_paper = i
            if "G" in house:
                last_glass = i
        prefix = [0]
        for minutes in travel:
            prefix.append(prefix[-1] + minutes)
        for last in (last_metal, last_paper, last_glass):
            if last > 0:
                total += prefix[last]
        return total
