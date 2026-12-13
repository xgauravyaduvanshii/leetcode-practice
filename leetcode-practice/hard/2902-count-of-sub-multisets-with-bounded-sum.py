# LeetCode 2902. Count of Sub-Multisets With Bounded Sum — Hard
# https://leetcode.com/problems/count-of-sub-multisets-with-bounded-sum/
# Submission 2211266353 — Accepted, Python3
#
# My thinking: I run a bounded-knapsack DP over the
# distinct values, using sliding-window prefix sums to
# handle each value's multiplicity in linear time. I add
# up the counts for sums from l to r, then multiply by
# one plus the count of zeros.

from typing import List


class Solution:
    def countSubMultisets(self, nums: List[int], l: int, r: int) -> int:
        MOD = 10 ** 9 + 7
        from collections import Counter
        from itertools import accumulate
        freq = Counter(nums)
        zero = freq.pop(0, 0)
        total = sum(v * c for v, c in freq.items())
        if l > total:
            return 0
        R = min(r, total)
        dp = [0] * (R + 1)
        dp[0] = 1
        for v, c in freq.items():
            new = [0] * (R + 1)
            for rem in range(v):
                if rem > R:
                    break
                arr = dp[rem:R + 1:v]
                pref = [0]
                pref.extend(accumulate(arr))
                L = len(arr)
                new[rem:R + 1:v] = [(pref[i + 1] - (pref[i - c] if i >= c else 0)) % MOD for i in range(L)]
            dp = new
        return sum(dp[l:R + 1]) % MOD * (zero + 1) % MOD
