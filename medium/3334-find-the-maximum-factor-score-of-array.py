# LeetCode 3334. Find the Maximum Factor Score of Array — Medium
# https://leetcode.com/problems/find-the-maximum-factor-score-of-array/
# Submission 2207119990 — Accepted, Python3

# My thinking:
# The array has at most 100 numbers, each at most 30, so I can simply
# try every option: remove nothing, or remove exactly one element, and
# take the best factor score. The factor score of a list is its GCD
# times its LCM, the score of a single number is the number squared,
# and the score of an empty list is 0. With such small numbers the
# brute force is far cheaper than any clever prefix/suffix trick.

import math
from typing import List


class Solution:
    def maxScore(self, nums: List[int]) -> int:
        def score(arr):
            if not arr:
                return 0
            g = 0
            l = 1
            for x in arr:
                g = math.gcd(g, x)
                l = l * x // math.gcd(l, x)
            return g * l

        best = score(nums)
        for i in range(len(nums)):
            best = max(best, score(nums[:i] + nums[i + 1:]))
        return best
