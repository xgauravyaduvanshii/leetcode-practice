# LeetCode 3713. Longest Balanced Substring I — Medium
# https://leetcode.com/problems/longest-balanced-substring-i/
# Submission 2208193053 — Accepted, Python3 (1701/1701)
#
# My thinking: a substring is balanced when every distinct
# letter in it occurs the same number of times. For each
# fixed left end I expand the right end one letter at a
# time, tracking how many distinct letters the window has
# (d) and the largest frequency of any letter in it (mx).
# The window is balanced exactly when its length equals
# d * mx: every frequency is at most mx, so if the total
# length is d copies of mx, every letter must occur exactly
# mx times. I keep the longest window where that equality
# holds. With n <= 1000 the O(n^2) scan is fast enough,
# using O(1) extra space for the 26 letter counts.
class Solution:
    def longestBalanced(self, s: str) -> int:
        n = len(s)
        best = 0
        for left in range(n):
            counts = [0] * 26
            distinct = 0
            max_freq = 0
            for right in range(left, n):
                idx = ord(s[right]) - 97
                if counts[idx] == 0:
                    distinct += 1
                counts[idx] += 1
                if counts[idx] > max_freq:
                    max_freq = counts[idx]
                length = right - left + 1
                if length == distinct * max_freq and length > best:
                    best = length
        return best
