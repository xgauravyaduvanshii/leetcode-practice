# LeetCode 3765. Complete Prime Number — Medium
# https://leetcode.com/problems/complete-prime-number/
# Submission 2208422055 — Accepted, Python3 (1857/1857)
#
# My thinking: a number is complete prime only when every prefix
# and every suffix is prime, so I just test each prefix and each
# suffix in turn and stop at the first one that is not prime. The
# primality test is plain trial division up to the square root,
# skipping even divisors after checking 2 — plenty fast since
# num has at most 10 digits.
class Solution:
    def completePrime(self, num: int) -> bool:
        s = str(num)
        for k in range(1, len(s) + 1):
            if not self._is_prime(int(s[:k])):
                return False
            if not self._is_prime(int(s[-k:])):
                return False
        return True

    def _is_prime(self, n: int) -> bool:
        if n < 2:
            return False
        if n % 2 == 0:
            return n == 2
        d = 3
        while d * d <= n:
            if n % d == 0:
                return False
            d += 2
        return True
