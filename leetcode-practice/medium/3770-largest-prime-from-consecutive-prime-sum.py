# LeetCode 3770. Largest Prime from Consecutive Prime Sum — Medium
# https://leetcode.com/problems/largest-prime-from-consecutive-prime-sum/
# Submission 2208431050 — Accepted, Python3 (1124/1124)
#
# My thinking: the sums I care about are the running totals of the
# primes starting from 2, so I sieve up to n once and then walk the
# primes in order, adding each to a running total. I stop as soon as
# the total passes n, and every time the total itself is prime I
# remember it — since the totals only grow, the last one remembered
# is the largest prime that is a consecutive-prime sum from 2.
class Solution:
    def largestPrime(self, n: int) -> int:
        is_prime = [True] * (n + 1)
        if n >= 0:
            is_prime[0] = False
        if n >= 1:
            is_prime[1] = False
        i = 2
        while i * i <= n:
            if is_prime[i]:
                for j in range(i * i, n + 1, i):
                    is_prime[j] = False
            i += 1
        total = 0
        answer = 0
        for p in range(2, n + 1):
            if is_prime[p]:
                total += p
                if total > n:
                    break
                if is_prime[total]:
                    answer = total
        return answer
