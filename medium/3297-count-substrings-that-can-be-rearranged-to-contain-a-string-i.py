# LeetCode 3297. Count Substrings That Can Be Rearranged to Contain a String I — Medium
# https://leetcode.com/problems/count-substrings-that-can-be-rearranged-to-contain-a-string-i/
# Submission 2207082834 — Accepted, Python3

# My thinking:
# A substring can be rearranged to contain word2 exactly when it holds
# every letter of word2 at least as often, so I slide a window over
# word1. For each left edge I grow the right edge until the window covers
# word2's counts; every longer ending from that left edge is valid too,
# so I add n - right substrings, then move the left edge on and shrink
# the window by one letter.

from typing import List


class Solution:
    def validSubstringCount(self, word1: str, word2: str) -> int:
        need = [0] * 26
        for ch in word2:
            need[ord(ch) - 97] += 1
        missing = sum(1 for c in need if c > 0)
        have = [0] * 26
        satisfied = 0
        n = len(word1)
        ans = 0
        right = 0
        for left in range(n):
            while right < n and satisfied < missing:
                idx = ord(word1[right]) - 97
                have[idx] += 1
                if have[idx] == need[idx]:
                    satisfied += 1
                right += 1
            if satisfied == missing:
                ans += n - right + 1
            idx = ord(word1[left]) - 97
            if have[idx] == need[idx]:
                satisfied -= 1
            have[idx] -= 1
        return ans
