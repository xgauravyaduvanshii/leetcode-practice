# LeetCode 2825. Make String a Subsequence Using Cyclic Increments — Medium
# https://leetcode.com/problems/make-string-a-subsequence-using-cyclic-increments/
# Submission 2205324813 — Accepted, Python3
#
# My thinking: greedy two pointers — walk str1 once, matching
# each str2 character with the same str1 character or its
# cyclic next letter ('z' wraps to 'a'). Each str1 character
# is used at most once and only for the earliest unmatched
# str2 character, which can never hurt a later match.
class Solution:
    def canMakeSubsequence(self, str1: str, str2: str) -> bool:
        j = 0
        for ch in str1:
            if j == len(str2):
                break
            nxt = "a" if ch == "z" else chr(ord(ch) + 1)
            if ch == str2[j] or nxt == str2[j]:
                j += 1
        return j == len(str2)
