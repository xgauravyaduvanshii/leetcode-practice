# LeetCode 3788. Maximum Score of a Split — Medium
# https://leetcode.com/problems/maximum-score-of-a-split/
# Submission 2208538836 — Accepted, Python3 (580/580)
#
# My thinking: the score of a split at i is the prefix sum up to i
# minus the minimum of the suffix after i. I precompute the suffix
# minimum from the right in one pass, then sweep i from the left,
# growing the prefix sum and taking the best prefix-minus-suffix
# value. Both passes are linear, so the whole thing is O(n).
from typing import List


class Solution:
    def maximumScore(self, nums: List[int]) -> int:
        n = len(nums)
        suf = [0] * n
        cur = 10 ** 18
        for i in range(n - 1, -1, -1):
            cur = min(cur, nums[i])
            suf[i] = cur
        ans = -10 ** 30
        pref = 0
        for i in range(n - 1):
            pref += nums[i]
            ans = max(ans, pref - suf[i + 1])
        return ans
