# LeetCode 4144. Sum of Subarray Extremum Ratios I — Easy
# https://leetcode.com/problems/sum-of-subarray-extremum-ratios-i/
# Submission 2220842518 — Accepted, Python3
#
# My thinking: n is at most 100, so for each start I extend
# the end while tracking the running max and min, and add
# max divided by min for every subarray.


class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        total = 0.0
        for i in range(len(nums)):
            cur_max = cur_min = nums[i]
            for j in range(i, len(nums)):
                cur_max = max(cur_max, nums[j])
                cur_min = min(cur_min, nums[j])
                total += cur_max / cur_min
        return total
