# LeetCode 3918. Sum of Primes Between Number and Its Reverse — Medium
# https://leetcode.com/problems/sum-of-primes-between-number-and-its-reverse/
# Submission 2208898694 — Accepted, Python3 (1000/1000 testcases)
#
# My thinking: I reverse the digits of n and take the inclusive range
# between n and its reverse, then add up every prime inside it. A
# number is prime when it is at least 2 and no divisor up to its
# square root divides it, so I test each candidate by trial division,
# skipping even divisors after 2. With n at most 1000 the range holds
# at most 1000 numbers and each test costs only a few divisions.
class Solution:
    def sumOfPrimesInRange(self, n: int) -> int:
        r = int(str(n)[::-1])
        lo, hi = min(n, r), max(n, r)
        total = 0
        for x in range(lo, hi + 1):
            if self._is_prime(x):
                total += x
        return total

    @staticmethod
    def _is_prime(x: int) -> bool:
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
