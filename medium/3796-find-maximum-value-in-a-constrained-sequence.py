# LeetCode 3796. Find Maximum Value in a Constrained Sequence — Medium
# https://leetcode.com/problems/find-maximum-value-in-a-constrained-sequence/
# Submission 2208552791 — Accepted, Python3 (844/844)
#
# My thinking: the tightest upper bound on each position comes from
# three facts: a[0] = 0, each restriction caps its own index, and
# neighbours differ by at most diff[i]. I start every bound at
# infinity (except a[0] = 0), apply the restrictions, then propagate
# the bounds forward (a[i] <= a[i-1] + diff[i-1]) and backward
# (a[i] <= a[i+1] + diff[i]). After both passes every bound is the
# largest value that position can possibly take, so the answer is the
# maximum bound.
from typing import List


class Solution:
    def findMaxVal(self, n: int, restrictions: List[List[int]], diff: List[int]) -> int:
        INF = 10 ** 18
        bound = [INF] * n
        bound[0] = 0
        for idx, maxVal in restrictions:
            bound[idx] = min(bound[idx], maxVal)
        for i in range(1, n):
            bound[i] = min(bound[i], bound[i - 1] + diff[i - 1])
        for i in range(n - 2, -1, -1):
            bound[i] = min(bound[i], bound[i + 1] + diff[i])
        return max(bound)
