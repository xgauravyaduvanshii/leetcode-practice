# LeetCode 3618. Split Array by Prime Indices — Medium
# https://leetcode.com/problems/split-array-by-prime-indices/
# Submission 2207973878 — Accepted, Python3 (730/730)
#
# My thinking: only the index matters, not the value, so I
# sieve the indices 0..n-1 once with the sieve of Eratosthenes
# (0 and 1 are not prime) and accumulate a signed difference:
# add values at prime indices, subtract the rest. The absolute
# value of that difference is |sum(A) - sum(B)|. Python ints
# are unbounded, so the 1e9-sized values and their sums never
# overflow. O(n log log n) time, O(n) space.
class Solution:
    def splitArray(self, nums: list[int]) -> int:
        n = len(nums)
        is_prime = [True] * n
        if n > 0:
            is_prime[0] = False
        if n > 1:
            is_prime[1] = False
        i = 2
        while i * i < n:
            if is_prime[i]:
                for j in range(i * i, n, i):
                    is_prime[j] = False
            i += 1
        diff = 0
        for idx, value in enumerate(nums):
            if is_prime[idx]:
                diff += value
            else:
                diff -= value
        return abs(diff)
