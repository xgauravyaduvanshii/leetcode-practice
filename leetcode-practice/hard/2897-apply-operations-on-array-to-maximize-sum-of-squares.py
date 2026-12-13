# LeetCode 2897. Apply Operations on Array to Maximize Sum of Squares — Hard
# https://leetcode.com/problems/apply-operations-on-array-to-maximize-sum-of-squares/
# Submission 2211265305 — Accepted, Python3
#
# My thinking: I count the set bits at each position
# across all numbers. The AND/OR operation can move bits
# freely between numbers, so I build the k chosen
# numbers by handing each of them one of every available
# bit, and add up their squares.

from typing import List


class Solution:
    def maxSum(self, nums: List[int], k: int) -> int:
        MOD = 10 ** 9 + 7
        cnt = [0] * 31
        for x in nums:
            b = 0
            while x:
                if x & 1:
                    cnt[b] += 1
                x >>= 1
                b += 1
        ans = 0
        for _ in range(k):
            val = 0
            for b in range(31):
                if cnt[b] > 0:
                    val |= 1 << b
                    cnt[b] -= 1
            ans = (ans + val * val) % MOD
        return ans
