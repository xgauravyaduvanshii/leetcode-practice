# LeetCode 3747. Count Distinct Integers After Removing Zeros — Medium
# https://leetcode.com/problems/count-distinct-integers-after-removing-zeros/
# Submission 2208290029 — Accepted, Python3 (1200/1200)
#
# My thinking: removing zeros can only shorten a
# number, so the distinct values written down are
# exactly the positive integers up to n with no zero
# digit: every such number is its own image, and any
# other image has its zeros stripped away to one of
# them. I count them by length: all shorter lengths
# contribute 9^l (first digit 1-9, the rest 1-9), then
# I walk n's digits from the left, adding (d - 1) *
# 9^(remaining) choices at each position where a smaller
# non-zero digit can go, stopping at the first zero,
# and adding 1 when n itself has no zero.
class Solution:
    def countDistinct(self, n: int) -> int:
        digits = [int(ch) for ch in str(n)]
        L = len(digits)
        total = 0
        for l in range(1, L):
            total += 9 ** l
        for i, d in enumerate(digits):
            if d == 0:
                break
            total += (d - 1) * (9 ** (L - 1 - i))
        else:
            total += 1
        return total
