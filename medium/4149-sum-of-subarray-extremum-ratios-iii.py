# LeetCode 4149. Sum of Subarray Extremum Ratios III — Medium
# https://leetcode.com/problems/sum-of-subarray-extremum-ratios-iii/
# Submission 2220993914 — Accepted, Python3
#
# My thinking: the minimum divided by the maximum, rounded
# down, is 1 only when both are equal, which means every
# element in the subarray is the same. Otherwise the minimum
# is smaller, so the ratio is 0. So I just count subarrays
# inside each run of equal values: a run of length L has
# L * (L + 1) / 2 subarrays.


class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        total = 0
        run = 1
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                run += 1
            else:
                total += run * (run + 1) // 2
                run = 1
        total += run * (run + 1) // 2
        return total
