# LeetCode 2396. Strictly Palindromic Number — Medium
# https://leetcode.com/problems/strictly-palindromic-number/
# Submission 2211414821 — Accepted, Python3
#
# My thinking: no number n >= 4 is strictly palindromic —
# in base n-2 the number is written "12", which is never a
# palindrome. The answer is always false.

class Solution:
    def isStrictlyPalindromic(self, n: int) -> bool:
        return False
