# LeetCode 2110. Number of Smooth Descent Periods of a Stock — Medium
# https://leetcode.com/problems/number-of-smooth-descent-periods-of-a-stock/
# Submission 2211409052 — Accepted, Python3
#
# My thinking: a smooth descent continues while each price
# is exactly one less than the previous. I track the length
# of the current run and add it to the total at every step.

from typing import List


class Solution:
    def getDescentPeriods(self, prices: List[int]) -> int:
        total = 1
        current = 1
        for i in range(1, len(prices)):
            if prices[i] == prices[i - 1] - 1:
                current += 1
            else:
                current = 1
            total += current
        return total
