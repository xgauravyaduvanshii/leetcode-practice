# LeetCode 4145. Count Subarrays With Exactly Two Equal Endpoints — Medium
# https://leetcode.com/problems/count-subarrays-with-exactly-two-equal-endpoints/
# Submission 2220842728 — Accepted, Python3
#
# My thinking: the two equal endpoints must be consecutive
# occurrences of their value, otherwise the value would occur
# three or more times inside. So each value with frequency f
# contributes f - 1 valid subarrays, which adds up to
# n minus the number of distinct values.


class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        return len(nums) - len(set(nums))
