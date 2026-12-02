# LeetCode 3584. Maximum Product of First and Last Elements of a Subsequence — Medium
# https://leetcode.com/problems/maximum-product-of-first-and-last-elements-of-a-subsequence/
# Submission 2207840002 — Accepted, Python3 (712/712)
#
# My thinking: for a subsequence of size m, the first element sits
# at some i and the last at some j, and there must be room for the
# m - 2 elements in between, so j - i >= m - 1. For a fixed last
# index j, the first index can be any i <= j - m + 1, and the best
# product with that j uses the largest or the smallest eligible
# first element (a negative last element wants the most negative
# first element, a positive one wants the largest). I scan j from
# left to right, growing the eligible prefix by one index at a
# time and keeping its running max and min, and take the best of
# nums[j] * prefixMax and nums[j] * prefixMin. O(n) time, O(1) space.
from typing import List


class Solution:
    def maximumProduct(self, nums: List[int], m: int) -> int:
        n = len(nums)
        best = None
        pref_max = nums[0]
        pref_min = nums[0]
        for j in range(m - 1, n):
            i = j - m + 1  # newest index eligible as the first element
            pref_max = max(pref_max, nums[i])
            pref_min = min(pref_min, nums[i])
            cand = max(nums[j] * pref_max, nums[j] * pref_min)
            best = cand if best is None else max(best, cand)
        return best
