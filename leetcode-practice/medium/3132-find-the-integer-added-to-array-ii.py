# LeetCode 3132. Find the Integer Added to Array II — Medium
# https://leetcode.com/problems/find-the-integer-added-to-array-ii/
# Submission 2206718796 — Accepted, Python3
#
# My thinking: after sorting both arrays, nums2[0] must come from
# one of the first three elements of nums1 (at most two elements
# are removed, so the smallest kept element is among the first
# three). Try each candidate shift x = nums2[0] - nums1[i] in
# increasing order and keep the first that works: a two-pointer
# check that matches nums1 + x against nums2 while allowing at
# most two skips in nums1.

from typing import List


class Solution:
    def minimumAddedInteger(self, nums1: List[int], nums2: List[int]) -> int:
        nums1.sort()
        nums2.sort()

        def can(x: int) -> bool:
            j = 0
            skipped = 0
            for v in nums1:
                if j < len(nums2) and v + x == nums2[j]:
                    j += 1
                else:
                    skipped += 1
                    if skipped > 2:
                        return False
            return j == len(nums2)

        candidates = sorted({nums2[0] - nums1[i] for i in range(3)})
        for x in candidates:
            if can(x):
                return x
        return candidates[0]
