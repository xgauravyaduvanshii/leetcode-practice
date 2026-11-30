# LeetCode 3044. Most Frequent Prime — Medium
# https://leetcode.com/problems/most-frequent-prime/
# Submission 2206396093 — Accepted, Python3
#
# My thinking: the board is at most 6x6, so I just walk every ray in
# all 8 directions from every cell, building each number digit by
# digit and counting every number over 10 that appears. Then I keep
# the prime with the highest count, breaking ties by the larger
# number, and return -1 when no prime over 10 shows up at all.
# Primality is plain trial division — the numbers have at most six
# digits, so checking divisors up to the square root is cheap.

from typing import List


class Solution:
    def mostFrequentPrime(self, mat: List[List[int]]) -> int:
        m, n = len(mat), len(mat[0])
        freq = {}
        dirs = [(0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1)]
        for r in range(m):
            for c in range(n):
                for dr, dc in dirs:
                    num = 0
                    rr, cc = r, c
                    while 0 <= rr < m and 0 <= cc < n:
                        num = num * 10 + mat[rr][cc]
                        if num > 10:
                            freq[num] = freq.get(num, 0) + 1
                        rr += dr
                        cc += dc
        primes = {num: cnt for num, cnt in freq.items() if self._is_prime(num)}
        if not primes:
            return -1
        return max(primes, key=lambda num: (primes[num], num))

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
