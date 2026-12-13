# LeetCode 3271. Hash Divided String — Medium
# https://leetcode.com/problems/hash-divided-string/
# Submission 2206965517 — Accepted, Python3

# My thinking:
# I just cut the string into blocks of k, add up each block's letter values
# (a is 0, b is 1, and so on), take the sum mod 26, and turn that back into
# a letter. One pass, nothing else to decide.

class Solution:
    def stringHash(self, s: str, k: int) -> str:
        out = []
        for i in range(0, len(s), k):
            total = 0
            for ch in s[i:i + k]:
                total += ord(ch) - ord("a")
            out.append(chr(ord("a") + total % 26))
        return "".join(out)
