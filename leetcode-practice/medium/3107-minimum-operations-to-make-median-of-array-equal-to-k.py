# LeetCode 3107. Minimum Operations to Make Median of Array Equal to K — Medium
# https://leetcode.com/problems/minimum-operations-to-make-median-of-array-equal-to-k/
# Submission 2206690114 — Accepted, Python3
#
# My thinking: sort the array — the median is the middle element.
# If it is below k, every element from the middle rightwards that
# is still below k must be raised to k (raising only the median
# would leave a smaller element in the middle's place); if it is
# above k, every element up to and including the middle that is
# above k must be lowered to k. The two cases never overlap, and
# the sum of those gaps is the minimum — each operation changes
# one element by one, so no cheaper route exists.

from typing import List


class Solution:
    def minOperationsToMakeMedianK(self, nums: List[int], k: int) -> int:
        a = sorted(nums)
        m = len(a) // 2
        ans = 0
        if a[m] < k:
            for i in range(m, len(a)):
                if a[i] < k:
                    ans += k - a[i]
        elif a[m] > k:
            for i in range(m + 1):
                if a[i] > k:
                    ans += a[i] - k
        return ans
