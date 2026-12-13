# LeetCode 3766. Minimum Operations to Make Binary Palindrome — Medium
# https://leetcode.com/problems/minimum-operations-to-make-binary-palindrome/
# Submission 2208424311 — Accepted, Python3 (1029/1029)
#
# My thinking: changing a number by 1 costs 1, so the cheapest
# way to reach a binary palindrome is simply the distance to the
# nearest one. I precompute every binary palindrome up to 20000
# (checking each number's bits directly), then for each query I
# binary-search that sorted list and take the closer of the two
# neighbours around it.
from bisect import bisect_left
from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> List[int]:
        palindromes = []
        for n in range(20001):
            b = bin(n)[2:]
            if b == b[::-1]:
                palindromes.append(n)
        answer = []
        for x in nums:
            i = bisect_left(palindromes, x)
            best = abs(palindromes[i] - x)
            if i > 0:
                best = min(best, abs(palindromes[i - 1] - x))
            answer.append(best)
        return answer
