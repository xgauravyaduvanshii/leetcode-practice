# LeetCode 3404. Count Special Subsequences — Medium
# https://leetcode.com/problems/count-special-subsequences/
# Submission 2207303673 — Accepted, Python3

# My thinking:
# The condition nums[p] * nums[r] == nums[q] * nums[s] is the same as
# nums[p] / nums[q] == nums[s] / nums[r], so a quadruple is fixed by
# two pairs with the same reduced ratio: a left pair (p, q) with
# p <= q - 2 and a right pair (s, r) with s >= r + 2. I group every
# left pair by its reduced ratio and record its q, and every right
# pair by its reduced ratio and record its r; both lists come out
# sorted because I sweep q and r in increasing order. For one ratio,
# every left pair combines with every right pair whose r is at least
# q + 2 (the gap r - q must be more than 1), which I count with a
# binary search per q. Values are at most
# 1000, so the reduced ratios are small exact fractions (math.gcd),
# never floats.

from bisect import bisect_right
from math import gcd
from typing import List


class Solution:
    def numberOfSubsequences(self, nums: List[int]) -> int:
        n = len(nums)
        left = {}
        for q in range(2, n):
            for p in range(q - 1):
                a, b = nums[p], nums[q]
                g = gcd(a, b)
                left.setdefault((a // g, b // g), []).append(q)
        right = {}
        for r in range(n - 2):
            for s in range(r + 2, n):
                a, b = nums[s], nums[r]
                g = gcd(a, b)
                right.setdefault((a // g, b // g), []).append(r)
        ans = 0
        for key, qs in left.items():
            rs = right.get(key)
            if not rs:
                continue
            m = len(rs)
            for q in qs:
                ans += m - bisect_right(rs, q + 1)
        return ans
