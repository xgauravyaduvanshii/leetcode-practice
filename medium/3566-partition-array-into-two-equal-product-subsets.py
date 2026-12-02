# LeetCode 3566. Partition Array into Two Equal Product Subsets — Medium
# https://leetcode.com/problems/partition-array-into-two-equal-product-subsets/
# Submission 2207813260 — Accepted, Python3 (721/721)
#
# My thinking: the two subsets must multiply to the same
# target, so the product of the whole array has to be target
# squared — otherwise the answer is false at once. Then I only
# need one non-empty proper subset whose product is target (its
# complement automatically has product target too). There are
# at most 12 numbers, so I enumerate every subset mask and
# check its product.
from typing import List


class Solution:
    def checkEqualPartitions(self, nums: List[int], target: int) -> bool:
        total = 1
        for x in nums:
            total *= x
        if total != target * target:
            return False
        n = len(nums)
        for mask in range(1, (1 << n) - 1):
            product = 1
            for i in range(n):
                if mask >> i & 1:
                    product *= nums[i]
            if product == target:
                return True
        return False
