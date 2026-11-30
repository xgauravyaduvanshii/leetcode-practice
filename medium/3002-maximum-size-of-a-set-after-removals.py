# LeetCode 3002. Maximum Size of a Set After Removals — Medium
# https://leetcode.com/problems/maximum-size-of-a-set-after-removals/
# Submission 2206288385 — Accepted, Python3
#
# My thinking: only distinct values matter, so I work with the two
# sets. Values in exactly one set are the most useful to keep, but
# I can keep at most n / 2 of each side's exclusive values because
# each array must lose exactly n / 2 elements. After keeping as
# many exclusives as allowed, the remaining slots are filled with
# shared values, which count once each no matter which array they
# come from.

from typing import List


class Solution:
    def maximumSetSize(self, nums1: List[int], nums2: List[int]) -> int:
        s1 = set(nums1)
        s2 = set(nums2)
        a = len(s1 - s2)
        b = len(s2 - s1)
        c = len(s1 & s2)
        n = len(nums1)
        x = min(a, n // 2)
        y = min(b, n // 2)
        return x + y + min(c, n - x - y)
