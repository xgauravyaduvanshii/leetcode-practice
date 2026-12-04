# LeetCode 4079. Prime Subset Selection I — Medium
# https://leetcode.com/problems/prime-subset-selection-i/
# Submission 2209451942 — Accepted, Python3
#
# My thinking: to select as many primes as possible under a sum cap,
# take the smallest primes first — any k primes cost at least as much
# as the k smallest, so the greedy choice never hurts. I sieve the
# primes up to n, then walk them in increasing order, adding each one
# while the running sum stays <= s.
class Solution:
    def maxPrimes(self, n: int, s: int) -> list[int]:
        if n < 2:
            return []
        is_prime = [True] * (n + 1)
        is_prime[0] = is_prime[1] = False
        for i in range(2, int(n ** 0.5) + 1):
            if is_prime[i]:
                for j in range(i * i, n + 1, i):
                    is_prime[j] = False
        res = []
        total = 0
        for p in range(2, n + 1):
            if is_prime[p]:
                if total + p > s:
                    break
                total += p
                res.append(p)
        return res
