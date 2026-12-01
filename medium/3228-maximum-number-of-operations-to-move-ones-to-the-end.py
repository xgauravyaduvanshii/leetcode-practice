# LeetCode 3228. Maximum Number of Operations to Move Ones to the End — Medium
# https://leetcode.com/problems/maximum-number-of-operations-to-move-ones-to-the-end/
# Submission 2206825253 — Accepted, Python3
#
# My thinking: one operation slides a single '1' right across a
# whole block of consecutive '0's, and each '1' can cross each
# zero block to its right at most once — moving the leftmost
# movable '1' first keeps the blocks separate and attains that
# bound. So scan left to right counting '1's; at the start of
# each zero block (a '0' whose previous character is '1') every
# '1' seen so far contributes one more operation.

class Solution:
    def maxOperations(self, s: str) -> int:
        ans = 0
        ones = 0
        for i, ch in enumerate(s):
            if ch == '1':
                ones += 1
            elif ones > 0 and (i == 0 or s[i - 1] == '1'):
                ans += ones
        return ans
