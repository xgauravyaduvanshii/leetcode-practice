# LeetCode 3075. Maximize Happiness of Selected Children — Medium
# https://leetcode.com/problems/maximize-happiness-of-selected-children/
# Submission 2206413434 — Accepted, Python3
#
# My thinking: in turn i every unselected child has lost i
# happiness, so the i-th child I pick is worth its original value
# minus i (and never less than zero). Picking the largest values
# first is best, so I sort descending and add max(0, h - i) for the
# first k children.

from typing import List


class Solution:
    def maximumHappinessSum(self, happiness: List[int], k: int) -> int:
        happiness.sort(reverse=True)
        return sum(max(0, h - i) for i, h in enumerate(happiness[:k]))
