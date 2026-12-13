# LeetCode 4139. Longest Subsequence With Prime Differences I — Easy
# https://leetcode.com/problems/longest-subsequence-with-prime-differences-i/
# Submission 2215930184 — Accepted, Python3
#
# My thinking: only the gaps between chosen indices
# matter, and a gap is usable exactly when it is
# prime. I sieve the primes up to n, then run a
# longest-chain DP: dp[i] is the best good
# subsequence ending at i, extended from any earlier
# j whose gap i - j is prime.

class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        is_prime = [True] * n
        if n > 0:
            is_prime[0] = False
        if n > 1:
            is_prime[1] = False
        for p in range(2, int(n ** 0.5) + 1):
            if is_prime[p]:
                for m in range(p * p, n, p):
                    is_prime[m] = False
        dp = [1] * n
        for i in range(n):
            best = 1
            for j in range(i):
                if is_prime[i - j] and dp[j] + 1 > best:
                    best = dp[j] + 1
            dp[i] = best
        return max(dp)
