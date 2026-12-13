# LeetCode 2981. Find Longest Special Substring That Occurs Thrice I — Medium
# https://leetcode.com/problems/find-longest-special-substring-that-occurs-thrice-i/
# Submission 2206262650 — Accepted, Python3
#
# My thinking: a special substring is one repeated letter, so any
# candidate of length k can only come from a run of that letter at
# least k long, and a run of length L holds L - k + 1 copies of it.
# I try lengths from longest to shortest, count how many copies of
# each letter's length-k substring the runs give, and the first
# length where some letter reaches 3 copies is the answer; if no
# length works, I return -1.

class Solution:
    def maximumLength(self, s: str) -> int:
        n = len(s)
        for k in range(n, 0, -1):
            cnt = {}
            i = 0
            while i < n:
                j = i
                while j < n and s[j] == s[i]:
                    j += 1
                length = j - i
                if length >= k:
                    cnt[s[i]] = cnt.get(s[i], 0) + length - k + 1
                i = j
            if any(v >= 3 for v in cnt.values()):
                return k
        return -1
