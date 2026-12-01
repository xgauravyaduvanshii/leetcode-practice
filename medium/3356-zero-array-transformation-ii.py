# LeetCode 3356. Zero Array Transformation II — Medium
# https://leetcode.com/problems/zero-array-transformation-ii/
# Submission 2207135851 — Accepted, Python3
#
# My thinking:
# With the first k queries, each index can be decremented by at most the
# sum of the vals of the queries covering it (each query's amount can be
# split per index however I like), so the array can become all zeros
# exactly when every index's covered sum reaches nums[i]. That check is
# a difference array plus one sweep, and it only gets easier as k grows,
# so the smallest working k is a binary search over k. If even all the
# queries together fall short, the answer is -1; if nums is already all
# zeros, the answer is 0.

from typing import List


class Solution:
    def minZeroArray(self, nums: List[int], queries: List[List[int]]) -> int:
        n = len(nums)

        def works(k: int) -> bool:
            diff = [0] * (n + 1)
            for i in range(k):
                l, r, v = queries[i]
                diff[l] += v
                if r + 1 < n:
                    diff[r + 1] -= v
            cur = 0
            for i in range(n):
                cur += diff[i]
                if cur < nums[i]:
                    return False
            return True

        if works(0):
            return 0
        if not works(len(queries)):
            return -1
        lo, hi = 1, len(queries)
        while lo < hi:
            mid = (lo + hi) // 2
            if works(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
