# LeetCode 3035. Maximum Palindromes After Operations — Medium
# https://leetcode.com/problems/maximum-palindromes-after-operations/
# Submission 2206388575 — Accepted, Python3
#
# My thinking: characters can be swapped freely between any words, so
# only the total multiset of letters matters. A word of length L
# needs L // 2 pairs of equal letters to become a palindrome (the
# middle character of an odd word is whatever single letter is left
# over). I count how many pairs the whole pool contains, sort the
# word lengths from shortest to longest, and greedily turn words into
# palindromes cheapest-first, spending the pairs as I go.

from collections import Counter
from typing import List


class Solution:
    def maxPalindromesAfterOperations(self, words: List[str]) -> int:
        pairs = sum(c // 2 for c in Counter("".join(words)).values())
        ans = 0
        for length in sorted(map(len, words)):
            if pairs >= length // 2:
                pairs -= length // 2
                ans += 1
            else:
                break
        return ans
