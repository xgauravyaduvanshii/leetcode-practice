# LeetCode 2930. Number of Strings Which Can Be Rearranged to Contain Substring — Medium
# https://leetcode.com/problems/number-of-strings-which-can-be-rearranged-to-contain-substring/
# Submission 2206032613 — Accepted, Python3
#
# My thinking: a string can be rearranged to contain "leet" exactly
# when it has at least one 'l', at least two 'e's, and at least one
# 't'. I count the complement by inclusion-exclusion over the three
# missing requirements: no 'l' (25^n strings), fewer than two 'e's
# (25^n plus n choices of one 'e' among 25s), no 't' (25^n) — then
# add back the pairwise overlaps and subtract the triple overlap,
# all modulo 1e9+7.
class Solution:
    def stringCount(self, n: int) -> int:
        MOD = 10 ** 9 + 7
        return (
            pow(26, n, MOD)
            - 3 * pow(25, n, MOD)
            - n * pow(25, n - 1, MOD)
            + 3 * pow(24, n, MOD)
            + 2 * n * pow(24, n - 1, MOD)
            - pow(23, n, MOD)
            - n * pow(23, n - 1, MOD)
        ) % MOD
