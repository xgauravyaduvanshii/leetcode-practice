# LeetCode 3556. Sum of Largest Prime Substrings — Medium
# https://leetcode.com/problems/sum-of-largest-prime-substrings/
# Submission 2207710337 — Accepted, Python3 (957/957)
#
# My thinking: the string is at most 10 characters long, so there
# are only 55 substrings — I can just enumerate them all. I build
# each substring's value digit by digit (leading zeros vanish on
# their own, since 0 * 10 + digit never keeps them) and keep the
# distinct values that are prime, tested by trial division up to
# the square root. The answer is the sum of the three largest
# primes found, or of all of them when fewer than three exist.
from typing import List


def is_prime(x: int) -> bool:
    if x < 2:
        return False
    if x % 2 == 0:
        return x == 2
    d = 3
    while d * d <= x:
        if x % d == 0:
            return False
        d += 2
    return True


class Solution:
    def sumOfLargestPrimes(self, s: str) -> int:
        primes = set()
        n = len(s)
        for i in range(n):
            v = 0
            for j in range(i, n):
                v = v * 10 + int(s[j])
                if is_prime(v):
                    primes.add(v)
        return sum(sorted(primes)[-3:])
