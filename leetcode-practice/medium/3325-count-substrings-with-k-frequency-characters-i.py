# LeetCode 3325. Count Substrings With K-Frequency Characters I — Medium
# https://leetcode.com/problems/count-substrings-with-k-frequency-characters-i/
# Submission 2207112127 — Accepted, Python3

# My thinking:
# The string is at most 3000 long, so for every start I can grow the
# end one character at a time, keeping the counts of the letters seen
# and the biggest count so far. Once some letter has appeared k times
# the window is valid, and it stays valid as it keeps growing, so I
# count it and move on. That is O(n^2) time and O(1) extra space.

from typing import List


class Solution:
    def numberOfSubstrings(self, s: str, k: int) -> int:
        n = len(s)
        total = 0
        for left in range(n):
            freq = [0] * 26
            best = 0
            for right in range(left, n):
                idx = ord(s[right]) - 97
                freq[idx] += 1
                if freq[idx] > best:
                    best = freq[idx]
                if best >= k:
                    total += 1
        return total
