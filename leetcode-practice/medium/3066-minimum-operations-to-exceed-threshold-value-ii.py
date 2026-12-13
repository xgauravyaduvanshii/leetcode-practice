# LeetCode 3066. Minimum Operations to Exceed Threshold Value II — Medium
# https://leetcode.com/problems/minimum-operations-to-exceed-threshold-value-ii/
# Submission 2206405887 — Accepted, Python3
#
# My thinking: the operation always takes the two smallest numbers,
# so a min-heap gives them directly. I keep combining the two
# smallest into 2*min + max until the smallest element reaches k;
# every operation is forced (the two smallest must be combined
# sooner or later), so the count is minimal. The numbers can grow
# past 32 bits, which Python handles naturally.

import heapq
from typing import List


class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        heap = nums[:]
        heapq.heapify(heap)
        ops = 0
        while heap[0] < k:
            x = heapq.heappop(heap)
            y = heapq.heappop(heap)
            heapq.heappush(heap, x * 2 + y)
            ops += 1
        return ops
