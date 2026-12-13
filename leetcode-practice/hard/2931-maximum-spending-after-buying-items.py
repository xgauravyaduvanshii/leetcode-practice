# LeetCode 2931. Maximum Spending After Buying Items — Hard
# https://leetcode.com/problems/maximum-spending-after-buying-items/
# Submission 2211274155 — Accepted, Python3
#
# My thinking: the cheapest item of each shop must go
# first and the dearest last, so I always sell the
# smallest available rightmost item next, using a heap
# over the shops' current last items and multiplying by
# the rising day number.

import heapq
from typing import List


class Solution:
    def maxSpending(self, values: List[List[int]]) -> int:
        heap = []
        for i, row in enumerate(values):
            heapq.heappush(heap, (row[-1], i, len(row) - 1))
        ans = 0
        day = 1
        while heap:
            v, i, j = heapq.heappop(heap)
            ans += v * day
            day += 1
            if j > 0:
                heapq.heappush(heap, (values[i][j - 1], i, j - 1))
        return ans
