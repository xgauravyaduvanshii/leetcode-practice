# LeetCode 3756. Concatenate Non-Zero Digits and Multiply by Sum II — Medium
# https://leetcode.com/problems/concatenate-non-zero-digits-and-multiply-by-sum-ii/
# Submission 2208407906 — Accepted, Python3 (523/523)
#
# My thinking: zeros never contribute, so I keep only the
# positions and values of the non-zero digits. A query then
# becomes a slice of that list, found with binary search. I
# precompute prefix values of the concatenated number modulo
# 1e9+7 (with powers of ten), and prefix sums of the digits,
# so each query's x and digit sum come out in O(1) and the
# answer is x * sum mod 1e9+7.
from bisect import bisect_left, bisect_right
from typing import List


class Solution:
    def sumAndMultiply(self, s: str, queries: List[List[int]]) -> List[int]:
        MOD = 10 ** 9 + 7
        positions = []
        digits = []
        for i, ch in enumerate(s):
            if ch != '0':
                positions.append(i)
                digits.append(ord(ch) - 48)
        k = len(digits)
        pref = [0] * (k + 1)
        pref_sum = [0] * (k + 1)
        pow10 = [1] * (k + 1)
        for i, d in enumerate(digits):
            pref[i + 1] = (pref[i] * 10 + d) % MOD
            pref_sum[i + 1] = pref_sum[i] + d
            pow10[i + 1] = pow10[i] * 10 % MOD
        answer = []
        for l, r in queries:
            left = bisect_left(positions, l)
            right = bisect_right(positions, r) - 1
            if left > right:
                answer.append(0)
                continue
            cnt = right - left + 1
            x = (pref[right + 1] - pref[left] * pow10[cnt]) % MOD
            total = pref_sum[right + 1] - pref_sum[left]
            answer.append(x * total % MOD)
        return answer
