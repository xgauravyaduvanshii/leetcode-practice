# LeetCode 2862. Maximum Element-Sum of a Complete Subset of Indices — Hard
# https://leetcode.com/problems/maximum-element-sum-of-a-complete-subset-of-indices/
# Submission 2211259078 — Accepted, Python3
#
# My thinking: two indices can be taken together exactly
# when their product is a perfect square, which happens
# when they share the same square-free kernel. I group
# the 1-based indices by kernel, add the values in each
# group, and keep the largest sum.

from typing import List


class Solution:
    def maximumSum(self, nums: List[int]) -> int:
        from collections import defaultdict
        groups = defaultdict(int)
        for idx, val in enumerate(nums, start=1):
            x = idx
            kernel = 1
            p = 2
            while p * p <= x:
                cnt = 0
                while x % p == 0:
                    x //= p
                    cnt += 1
                if cnt & 1:
                    kernel *= p
                p += 1 if p == 2 else 2
            if x > 1:
                kernel *= x
            groups[kernel] += val
        return max(groups.values())
