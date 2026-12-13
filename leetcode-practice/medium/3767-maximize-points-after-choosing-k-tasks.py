# LeetCode 3767. Maximize Points After Choosing K Tasks — Medium
# https://leetcode.com/problems/maximize-points-after-choosing-k-tasks/
# Submission 2208427998 — Accepted, Python3 (590/590)
#
# My thinking: start by doing every task with technique 1, then
# consider switching a task to technique 2 only when it gains
# points. At least k tasks must stay on technique 1, so at most
# n - k tasks may switch — and the best switches are the largest
# positive gains, so I sort the gains and take the top ones.
from typing import List


class Solution:
    def maxPoints(self, technique1: List[int], technique2: List[int], k: int) -> int:
        total = sum(technique1)
        deltas = sorted((b - a for a, b in zip(technique1, technique2)), reverse=True)
        for d in deltas[:len(technique1) - k]:
            if d > 0:
                total += d
        return total
