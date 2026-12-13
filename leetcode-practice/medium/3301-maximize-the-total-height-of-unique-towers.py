# LeetCode 3301. Maximize the Total Height of Unique Towers — Medium
# https://leetcode.com/problems/maximize-the-total-height-of-unique-towers/
# Submission 2207086098 — Accepted, Python3

# My thinking:
# To maximise the total with all distinct heights, I sort the caps from
# largest to smallest and give each tower the biggest height still free:
# its own cap, or one less than the previous tower's height, whichever is
# smaller. If that ever drops to zero or below, no assignment works and
# the answer is -1.

from typing import List


class Solution:
    def maximumTotalSum(self, maximumHeight: List[int]) -> int:
        maximumHeight.sort(reverse=True)
        total = 0
        prev = float("inf")
        for cap in maximumHeight:
            cur = min(cap, prev - 1)
            if cur <= 0:
                return -1
            total += cur
            prev = cur
        return total
