# LeetCode 3335. Total Characters in String After Transformations I — Medium
# https://leetcode.com/problems/total-characters-in-string-after-transformations-i/
# Submission 2207122870 — Accepted, Python3

# My thinking:
# Only how many of each letter there are matters, not their order. In
# one step every letter moves to the next one, except 'z', which becomes
# both 'a' and 'b'. So the new count of 'a' is the old count of 'z',
# the new count of 'b' is the old count of 'a' plus the old count of
# 'z', and every other letter just takes the count of the letter before
# it. Repeating that t times over 26 counts and adding them up, modulo
# 1,000,000,007 at every step, gives the final length.

from typing import List


class Solution:
    def lengthAfterTransformations(self, s: str, t: int) -> int:
        MOD = 10 ** 9 + 7
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1
        for _ in range(t):
            z = cnt[25]
            cnt = [z, (cnt[0] + z) % MOD] + cnt[1:25]
        return sum(cnt) % MOD
