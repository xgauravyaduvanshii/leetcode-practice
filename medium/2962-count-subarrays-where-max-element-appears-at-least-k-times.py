# LeetCode 2962. Count Subarrays Where Max Element Appears at Least K Times — Medium
# https://leetcode.com/problems/count-subarrays-where-max-element-appears-at-least-k-times/
# Submission 2211418132 — Accepted, Python3
#
# My thinking: two pointers — I expand the right end, and
# whenever the window holds k copies of the max, every left
# choice up to the current left edge gives a valid subarray.

from typing import List


class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        max_value = max(nums)
        left = 0
        count = 0
        result = 0
        for right, num in enumerate(nums):
            if num == max_value:
                count += 1
            while count == k:
                if nums[left] == max_value:
                    count -= 1
                left += 1
            result += left
        return result
