# LeetCode 3355. Zero Array Transformation I — Medium
# https://leetcode.com/problems/zero-array-transformation-i/
# Submission 2207133671 — Accepted, Python3
#
# My thinking:
# Each query lets me decrement any subset of its range by 1, so over all
# queries an index can be decremented at most once per query covering it
# — the total coverage of that index. The array can become all zeros
# exactly when every index is covered at least nums[i] times. I count
# the coverage with a difference array: +1 at each query's start, -1
# just past its end, then one prefix-sum sweep checks every index.

from typing import List


class Solution:
    def isZeroArray(self, nums: List[int], queries: List[List[int]]) -> bool:
        n = len(nums)
        diff = [0] * (n + 1)
        for l, r in queries:
            diff[l] += 1
            if r + 1 < n:
                diff[r + 1] -= 1
        cur = 0
        for i in range(n):
            cur += diff[i]
            if cur < nums[i]:
                return False
        return True
