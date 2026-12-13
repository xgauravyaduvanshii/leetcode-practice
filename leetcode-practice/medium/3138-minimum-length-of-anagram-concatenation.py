# LeetCode 3138. Minimum Length of Anagram Concatenation — Medium
# https://leetcode.com/problems/minimum-length-of-anagram-concatenation/
# Submission 2206725740 — Accepted, Python3
#
# My thinking: the answer must divide the length, so try every
# divisor d from smallest upward and take the first that works:
# every block of length d must be an anagram of the first block,
# i.e. have the same letter counts. The first working d is the
# minimum because divisors are tried in increasing order.

from collections import Counter


class Solution:
    def minAnagramLength(self, s: str) -> int:
        n = len(s)
        for d in range(1, n + 1):
            if n % d:
                continue
            base = Counter(s[:d])
            ok = True
            for i in range(d, n, d):
                if Counter(s[i:i + d]) != base:
                    ok = False
                    break
            if ok:
                return d
        return n
