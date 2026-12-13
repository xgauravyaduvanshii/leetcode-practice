# LeetCode 3202. Find the Maximum Length of Valid Subsequence II — Medium
# https://leetcode.com/problems/find-the-maximum-length-of-valid-subsequence-ii/
# Submission 2206764902 — Accepted, Python3
#
# My thinking: a valid subsequence has (a[i] + a[i+1]) % k
# equal to the same value for every adjacent pair. Fix that
# target sum val (k choices). Scanning left to right, dp[r]
# is the best length of a valid subsequence ending with
# remainder r; an element with remainder r extends any
# subsequence ending in need = (val - r) % k. Taking the best
# over all val gives the answer.

from typing import List


class Solution:
    def maximumLength(self, nums: List[int], k: int) -> int:
        ans = 0
        for val in range(k):
            dp = [0] * k
            for x in nums:
                r = x % k
                need = (val - r) % k
                cand = dp[need] + 1 if dp[need] else 1
                if cand > dp[r]:
                    dp[r] = cand
            ans = max(ans, max(dp))
        return ans
