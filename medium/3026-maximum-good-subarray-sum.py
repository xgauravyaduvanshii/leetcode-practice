# LeetCode 3026. Maximum Good Subarray Sum — Medium
# https://leetcode.com/problems/maximum-good-subarray-sum/
# Submission 2206377749 — Accepted, Python3
#
# My thinking: a subarray nums[i..j] is good when |nums[i] - nums[j]|
# is k, and its sum is the prefix sum up to j minus the prefix sum
# before i. So for each right end j I only need, for the values
# nums[j] - k and nums[j] + k, the smallest prefix sum seen so far at
# a position holding that value. I keep that best prefix per value in
# a dictionary and update it after each step, so every end is handled
# in constant time. One edge case: when k is 0, a single-element
# subarray is good too (|x - x| = 0), so the best single element is
# also a candidate. If no good subarray exists the answer is 0.

from typing import List


class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        best = {}
        pref = 0
        ans = None
        for v in nums:
            pref += v
            for target in (v - k, v + k):
                if target in best:
                    cand = pref - best[target]
                    ans = cand if ans is None else max(ans, cand)
            before = pref - v
            if v not in best or before < best[v]:
                best[v] = before
        if k == 0:
            single = max(nums)
            ans = single if ans is None else max(ans, single)
        return 0 if ans is None else ans
