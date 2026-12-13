# LeetCode 3101. Count Alternating Subarrays — Medium
# https://leetcode.com/problems/count-alternating-subarrays/
# Submission 2206663210 — Accepted, Python3
#
# My thinking: scan once, tracking the length of the alternating
# run ending at each position — it grows by one while neighbours
# differ and resets to one on an equal pair. Every alternating
# subarray ending here is a suffix of that run, so the run length
# itself is exactly how many new subarrays this position adds.

from typing import List


class Solution:
    def countAlternatingSubarrays(self, nums: List[int]) -> int:
        ans = 0
        run = 0
        prev = -1
        for x in nums:
            if x != prev:
                run += 1
            else:
                run = 1
            prev = x
            ans += run
        return ans
