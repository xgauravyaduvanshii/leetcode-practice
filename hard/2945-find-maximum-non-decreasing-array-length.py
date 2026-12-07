# LeetCode 2945. Find Maximum Non-decreasing Array Length — Hard
# https://leetcode.com/problems/find-maximum-non-decreasing-array-length/
# Submission 2211276228 — Accepted, Python3
#
# My thinking: I keep prefix sums and a heap of candidate
# split points, each labelled with how many parts the
# prefix can form and where its last part starts. At each
# position I take the best candidate whose last part fits,
# then push the new split point.

import heapq
from typing import List


class Solution:
    def findMaximumLength(self, nums: List[int]) -> int:
        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x
        dp = [0] * (n + 1)
        heap = [(0, 0, 0)]
        best_parts = -1
        best_pref = -1
        for i in range(1, n + 1):
            pi = pref[i]
            while heap and heap[0][0] <= pi:
                t, pj, pc = heapq.heappop(heap)
                if pc > best_parts or (pc == best_parts and pj > best_pref):
                    best_parts = pc
                    best_pref = pj
            dp[i] = best_parts + 1
            last = pi - best_pref
            heapq.heappush(heap, (pi + last, pi, dp[i]))
        return dp[n]
