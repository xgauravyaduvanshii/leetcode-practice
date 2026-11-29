# LeetCode 2947. Count Beautiful Substrings I — Medium
# https://leetcode.com/problems/count-beautiful-substrings-i/
# Submission 2206051636 — Accepted, Python3
#
# My thinking: a substring is beautiful when it has the same number
# of vowels and consonants and their product is divisible by k. I
# just enumerate every substring, counting vowels and consonants as
# I extend the right end, and add one whenever both conditions
# hold.
class Solution:
    def beautifulSubstrings(self, s: str, k: int) -> int:
        vowels = set('aeiou')
        n = len(s)
        ans = 0
        for i in range(n):
            v = 0
            c = 0
            for j in range(i, n):
                if s[j] in vowels:
                    v += 1
                else:
                    c += 1
                if v == c and (v * c) % k == 0:
                    ans += 1
        return ans
