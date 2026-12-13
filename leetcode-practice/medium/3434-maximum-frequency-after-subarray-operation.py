# LeetCode 3434. Maximum Frequency After Subarray Operation — Medium
# https://leetcode.com/problems/maximum-frequency-after-subarray-operation/
# Submission 2207362924 — Accepted, Python3

# My thinking:
# Adding x to one subarray can only turn one other value into k, so I
# try every value v that could be converted and keep the best result.
# For a fixed v, a subarray gains one k for every v inside it and loses
# one k for every k inside it, so its gain is (#v inside) - (#k
# inside). Scoring +1 for v, -1 for k and 0 for anything else turns
# this into a maximum-subarray problem, solved in one pass with
# Kadane's algorithm (an empty subarray means "do nothing", gain 0).
# The answer is the k's already present plus the best gain over all v.

from typing import List


class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        base = nums.count(k)
        best = base
        for v in range(1, 51):
            if v == k:
                continue
            cur = 0
            gain = 0
            for x in nums:
                if x == v:
                    cur += 1
                elif x == k:
                    cur -= 1
                if cur < 0:
                    cur = 0
                gain = max(gain, cur)
            best = max(best, base + gain)
        return best
