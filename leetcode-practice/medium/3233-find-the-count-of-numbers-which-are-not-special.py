# LeetCode 3233. Find the Count of Numbers Which Are Not Special — Medium
# https://leetcode.com/problems/find-the-count-of-numbers-which-are-not-special/
# Submission 2206827395 — Accepted, Python3
#
# My thinking: a number has exactly 2 proper divisors exactly
# when it has exactly 3 divisors in total, and that happens only
# for squares of primes (divisors 1, p, p^2). So sieve the primes
# up to sqrt(r), count how many of their squares land inside
# [l, r], and subtract that count from the interval length.

import math


class Solution:
    def nonSpecialCount(self, l: int, r: int) -> int:
        limit = int(math.isqrt(r)) + 1
        is_prime = [True] * (limit + 1)
        is_prime[0] = False
        if limit >= 1:
            is_prime[1] = False
        for i in range(2, int(limit ** 0.5) + 1):
            if is_prime[i]:
                for j in range(i * i, limit + 1, i):
                    is_prime[j] = False
        special = 0
        for p in range(2, limit + 1):
            if is_prime[p]:
                sq = p * p
                if l <= sq <= r:
                    special += 1
        return (r - l + 1) - special
