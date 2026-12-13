# LeetCode 2100. Find Good Days to Rob the Bank — Medium
# https://leetcode.com/problems/find-good-days-to-rob-the-bank/
# Submission 2211403487 — Accepted, Python3
#
# My thinking: I count consecutive non-increasing days to
# the left of each day and non-decreasing days to the right.
# A day is good when both counts reach time.

from typing import List


class Solution:
    def goodDaysToRobBank(self, security: List[int], time: int) -> List[int]:
        n = len(security)
        non_increasing = [0] * n
        non_decreasing = [0] * n
        for i in range(1, n):
            if security[i] <= security[i - 1]:
                non_increasing[i] = non_increasing[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if security[i] <= security[i + 1]:
                non_decreasing[i] = non_decreasing[i + 1] + 1
        return [i for i in range(n) if non_increasing[i] >= time and non_decreasing[i] >= time]
