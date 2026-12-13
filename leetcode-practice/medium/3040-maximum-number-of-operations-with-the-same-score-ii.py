# LeetCode 3040. Maximum Number of Operations With the Same Score II — Medium
# https://leetcode.com/problems/maximum-number-of-operations-with-the-same-score-ii/
# Submission 2206392378 — Accepted, Python3
#
# My thinking: the first operation fixes the score, and there are
# only three possible first operations (first two, last two, first
# plus last), so I try each candidate score. For a fixed score, the
# answer on an interval [l, r] is a plain interval DP with exactly
# three moves — delete the first two, the last two, or the first and
# last, each only when its sum is the score. There is no "skip" move:
# deletions only ever touch the current ends, so the remaining array
# is always exactly the interval, and an element left undeleted
# stays the first element. With n up to 2000 a memoised recursion
# blows the memory limit, so the DP is filled by interval length in
# a numpy array (stored 1-based so the empty intervals read as zero
# padding) — O(n^2) time in vectorised steps and one small int16
# table per score.

from typing import List

import numpy as np


class Solution:
    def maxOperations(self, nums: List[int]) -> int:
        n = len(nums)
        a = np.array(nums, dtype=np.int64)
        best = 0
        for s in {int(a[0] + a[1]), int(a[0] + a[-1]), int(a[-1] + a[-2])}:
            # D[l + 1, r + 1] = best on nums[l..r]; row > col stays 0.
            D = np.zeros((n + 2, n + 2), dtype=np.int16)
            for length in range(2, n + 1):
                l = np.arange(n - length + 1)
                r = l + length - 1
                c1 = np.where(a[l] + a[l + 1] == s, D[l + 3, r + 1] + 1, -1)
                c2 = np.where(a[r - 1] + a[r] == s, D[l + 1, r - 1] + 1, -1)
                c3 = np.where(a[l] + a[r] == s, D[l + 2, r] + 1, -1)
                D[l + 1, r + 1] = np.maximum(np.maximum(np.maximum(c1, c2), c3), 0)
            best = max(best, int(D[1, n]))
        return best
