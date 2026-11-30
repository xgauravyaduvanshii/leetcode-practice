# LeetCode 3007. Maximum Number That Sum of the Prices Is Less Than or Equal to K — Medium
# https://leetcode.com/problems/maximum-number-that-sum-of-the-prices-is-less-than-or-equal-to-k/
# Submission 2206299043 — Accepted, Python3
#
# My thinking: the price of a number counts its set bits at
# positions that are multiples of x, and the total price up to n
# can be counted in closed form: for each such bit position p, the
# bit is set in half of every 2^p cycle, plus a partial cycle at
# the end. That total only grows with n, so I build the biggest
# affordable number greedily from the top bit down, keeping each
# bit only while the total price stays within k.

class Solution:
    def findMaximumNumber(self, k: int, x: int) -> int:
        acc = lambda n: sum(((n + 1) // (1 << p)) * (1 << (p - 1)) + max(0, (n + 1) % (1 << p) - (1 << (p - 1))) for p in range(x, 61, x))
        ans = 0
        for bit in range(60, -1, -1):
            cand = ans | (1 << bit)
            if acc(cand) <= k: ans = cand
        return ans
