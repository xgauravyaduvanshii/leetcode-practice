# LeetCode 2926. Maximum Balanced Subsequence Sum — Hard
# https://leetcode.com/problems/maximum-balanced-subsequence-sum/
# Submission 2211272143 — Accepted, Python3
#
# My thinking: a balanced pair needs nums[j] - nums[i]
# >= j - i, which is the same as nums[j] - j >= nums[i]
# - i. I compress those keys and keep a Fenwick tree of
# the best subsequence sum ending at each key, so every
# new element extends the best sum at or below its own
# key.

from typing import List


class Solution:
    def maxBalancedSubsequenceSum(self, nums: List[int]) -> int:
        vals = sorted({x - i for i, x in enumerate(nums)})
        comp = {v: i + 1 for i, v in enumerate(vals)}
        m = len(vals)
        bit = [0] * (m + 2)
        def query(idx):
            res = 0
            while idx > 0:
                if bit[idx] > res:
                    res = bit[idx]
                idx -= idx & -idx
            return res
        def update(idx, val):
            while idx <= m:
                if val > bit[idx]:
                    bit[idx] = val
                idx += idx & -idx
        ans = -10 ** 18
        for i, x in enumerate(nums):
            idx = comp[x - i]
            best = query(idx)
            dp = x + best
            if dp > ans:
                ans = dp
            if dp > 0:
                update(idx, dp)
        return ans
