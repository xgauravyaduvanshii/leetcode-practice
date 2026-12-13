# LeetCode 3326. Minimum Division Operations to Make Array Non Decreasing — Medium
# https://leetcode.com/problems/minimum-division-operations-to-make-array-non-decreasing/
# Submission 2207113895 — Accepted, Python3

# My thinking:
# Dividing a number by its greatest proper divisor replaces it with its
# smallest prime factor, and a prime cannot be reduced any further, so
# each element can usefully change at most once. Working from right to
# left, an element only needs to change when it is bigger than its right
# neighbour, and then only its smallest prime factor can help; shrinking
# an element that already fits would only make life harder for the
# element to its left. If even the smallest prime factor is still too
# big, the array can never be fixed. The smallest prime factors come
# from a sieve: the primes up to the square root are found first, then
# each prime stamps its multiples, largest prime first, so the smallest
# prime factor is the one that writes last.

from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        limit = max(nums)
        root = int(limit ** 0.5) + 1
        is_comp = bytearray(root)
        primes = []
        for i in range(2, root):
            if not is_comp[i]:
                primes.append(i)
                is_comp[i * i:root:i] = b"\x01" * ((root - 1 - i * i) // i + 1)
        spf = list(range(limit + 1))
        for p in reversed(primes):
            start = p * p
            spf[start:limit + 1:p] = [p] * ((limit - start) // p + 1)
        ops = 0
        nxt = nums[-1]
        for i in range(len(nums) - 2, -1, -1):
            if nums[i] <= nxt:
                nxt = nums[i]
            else:
                p = spf[nums[i]]
                if p > nxt:
                    return -1
                ops += 1
                nxt = p
        return ops
