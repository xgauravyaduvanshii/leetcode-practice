# LeetCode 3867. Sum of GCD of Formed Pairs — Medium
# https://leetcode.com/problems/sum-of-gcd-of-formed-pairs/
# Submission 2208811151 — Accepted, Python3 (1012/1012)
#
# My thinking: prefixGcd[i] is gcd(nums[i], the running maximum so far)
# — the maximum only grows, so each entry is the gcd of its element
# with everything before it. After sorting, I pair the smallest with
# the largest, then the next smallest with the next largest, and add
# the gcd of each pair; with an odd length the middle element is simply
# left unpaired and ignored.
import math


class Solution:
    def gcdSum(self, nums: list[int]) -> int:
        prefix_gcd = []
        running_max = 0
        for value in nums:
            running_max = max(running_max, value)
            prefix_gcd.append(math.gcd(value, running_max))
        prefix_gcd.sort()
        total = 0
        left, right = 0, len(prefix_gcd) - 1
        while left < right:
            total += math.gcd(prefix_gcd[left], prefix_gcd[right])
            left += 1
            right -= 1
        return total
