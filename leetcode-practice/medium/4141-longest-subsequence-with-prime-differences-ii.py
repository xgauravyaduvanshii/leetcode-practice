# LeetCode 4141. Longest Subsequence With Prime Differences II — Medium
# https://leetcode.com/problems/longest-subsequence-with-prime-differences-ii/
# Submission 2215933769 — Accepted, Python3
#
# My thinking: two values can sit next to each other
# in a good subsequence exactly when their absolute
# difference is prime. I sieve the primes up to the
# actual value range in the input (odd numbers only,
# since every prime above 2 is odd), then run a
# longest-chain DP over the array: dp[i] extends the
# best earlier j whose value differs from nums[i] by
# a prime. Sizing the sieve to the real range keeps
# it fast even when the method runs once per test
# case. (First attempt sieved to 10**7 every call
# and timed out; this version was accepted.)

class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        limit = max(nums) - min(nums)
        # Odd-only sieve: index i stands for the number 2*i + 1.
        size = limit // 2 + 1
        is_odd_prime = bytearray(b"\x01") * size
        if size > 0:
            is_odd_prime[0] = 0  # 1 is not prime
        p = 3
        while p * p <= limit:
            if is_odd_prime[p // 2]:
                start = p * p
                is_odd_prime[start // 2:size:p] = (
                    b"\x00" * ((size - 1 - start // 2) // p + 1)
                )
            p += 2

        def is_prime(d):
            if d == 2:
                return True
            if d < 2 or d % 2 == 0:
                return False
            return bool(is_odd_prime[d // 2])

        n = len(nums)
        dp = [1] * n
        best = 1
        for i in range(n):
            ai = nums[i]
            dpi = 1
            for j in range(i):
                if is_prime(abs(ai - nums[j])):
                    if dp[j] + 1 > dpi:
                        dpi = dp[j] + 1
            dp[i] = dpi
            if dpi > best:
                best = dpi
        return best
