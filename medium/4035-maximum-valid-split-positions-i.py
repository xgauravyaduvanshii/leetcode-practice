# LeetCode 4035. Maximum Valid Split Positions I — Medium
# https://leetcode.com/problems/maximum-valid-split-positions-i/
# Submission 2209307597 — Accepted, Python3
#
# My thinking: a split position is valid when the gcd of the left
# part equals the gcd of the right part. Prefix gcds and suffix
# gcds let me count the valid splits of any array in one linear
# pass. I may remove at most one element, so I score the original
# array and every array made by deleting exactly one element, and
# keep the best score.
class Solution:
    def maxValidSplits(self, nums: list[int]) -> int:
        from math import gcd

        def score(arr):
            m = len(arr)
            if m < 2:
                return 0
            pref = [0] * m
            g = 0
            for i, x in enumerate(arr):
                g = gcd(g, x)
                pref[i] = g
            suff = [0] * m
            g = 0
            for i in range(m - 1, -1, -1):
                g = gcd(g, arr[i])
                suff[i] = g
            return sum(1 for i in range(m - 1) if pref[i] == suff[i + 1])

        ans = score(nums)
        n = len(nums)
        for r in range(n):
            arr = nums[:r] + nums[r + 1:]
            ans = max(ans, score(arr))
        return ans
