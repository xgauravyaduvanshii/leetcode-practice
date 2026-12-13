# LeetCode 3862. Find the Smallest Balanced Index — Medium
# https://leetcode.com/problems/find-the-smallest-balanced-index/
# Submission 2208789337 — Accepted, Python3 (915/915)
#
# My thinking: an index is balanced when the sum to its left equals the
# product to its right, with an empty left sum of 0 and an empty right
# product of 1. I precompute suffix products from the right, capping
# them at 10**15 — safely above the largest possible left sum
# (10**5 * 10**9 = 10**14), so a capped product can never falsely match
# a left sum. Then I scan left to right with a running sum and return
# the first index where the running sum equals the suffix product.


class Solution:
    def smallestBalancedIndex(self, nums: list[int]) -> int:
        cap = 10 ** 15
        n = len(nums)
        suffix = [1] * (n + 1)
        for i in range(n - 1, -1, -1):
            suffix[i] = min(suffix[i + 1] * nums[i], cap)
        left_sum = 0
        for i, value in enumerate(nums):
            if left_sum == suffix[i + 1]:
                return i
            left_sum += value
        return -1
