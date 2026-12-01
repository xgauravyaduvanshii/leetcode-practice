# LeetCode 3503. Longest Palindrome After Substring Concatenation I — Medium
# https://leetcode.com/problems/longest-palindrome-after-substring-concatenation-i/
# Submission 2207474931 — Accepted, Python3
#
# My thinking: with both strings at most 30 long there are only about
# 465 substrings of each, so just try every pair: a substring of s
# (possibly empty) followed by a substring of t (possibly empty), and
# keep the longest concatenation that reads the same forwards and
# backwards. The empty substring on either side covers palindromes
# that live entirely in one string, and a single character is always
# available, so the answer is at least 1. Skipping pairs that cannot
# beat the best length found so far keeps the ~216k pairs fast.
class Solution:
    def longestPalindrome(self, s: str, t: str) -> int:
        def substrings(x: str):
            out = [""]
            for i in range(len(x)):
                for j in range(i + 1, len(x) + 1):
                    out.append(x[i:j])
            return out

        ss = substrings(s)
        tt = substrings(t)
        best = 1
        for a in ss:
            for b in tt:
                if len(a) + len(b) <= best:
                    continue
                c = a + b
                if c == c[::-1]:
                    best = len(c)
        return best
