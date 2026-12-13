# LeetCode 3868. Minimum Cost to Equalize Arrays Using Swaps — Medium
# https://leetcode.com/problems/minimum-cost-to-equalize-arrays-using-swaps/
# Submission 2208825934 — Accepted, Python3 (960/960)
#
# My thinking: swapping inside one array is free, so only the multisets
# of the two arrays matter — the arrays just need the same count of each
# value. If any value appears an odd number of times across both arrays,
# the counts can never be split evenly and the answer is -1. Otherwise,
# each cross-array swap at one index fixes two misplaced values (one in
# each direction), so the cost is the total count difference summed over
# all values, divided by 4.
from collections import Counter


class Solution:
    def minCost(self, nums1: list[int], nums2: list[int]) -> int:
        count1 = Counter(nums1)
        count2 = Counter(nums2)
        total_diff = 0
        for value in set(count1) | set(count2):
            if (count1[value] + count2[value]) % 2 == 1:
                return -1
            total_diff += abs(count1[value] - count2[value])
        return total_diff // 4
