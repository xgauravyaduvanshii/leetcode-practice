# LeetCode 2954. Count the Number of Infection Sequences — Hard
# https://leetcode.com/problems/count-the-number-of-infection-sequences/
# Submission 2211280667 — Accepted, Python3
#
# My thinking: the gaps between sick people are
# independent. The two end gaps can be infected in only
# one order each, while an inner gap of size g contributes
# a factor of 2^(g-1). I divide the total factorial by
# the factorials of the gap sizes to interleave the gaps.

from typing import List


class Solution:
    def numberOfSequence(self, n: int, sick: List[int]) -> int:
        MOD = 10 ** 9 + 7
        total = n - len(sick)
        fact = [1] * (n + 1)
        for i in range(1, n + 1):
            fact[i] = fact[i - 1] * i % MOD
        inv_fact = [1] * (n + 1)
        inv_fact[n] = pow(fact[n], MOD - 2, MOD)
        for i in range(n, 0, -1):
            inv_fact[i - 1] = inv_fact[i] * i % MOD
        ans = fact[total]
        left = sick[0]
        right = n - 1 - sick[-1]
        ans = ans * inv_fact[left] % MOD
        ans = ans * inv_fact[right] % MOD
        for i in range(len(sick) - 1):
            g = sick[i + 1] - sick[i] - 1
            if g:
                ans = ans * inv_fact[g] % MOD
                ans = ans * pow(2, g - 1, MOD) % MOD
        return ans
