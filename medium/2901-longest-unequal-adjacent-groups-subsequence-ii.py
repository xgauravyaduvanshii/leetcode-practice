# LeetCode 2901. Longest Unequal Adjacent Groups Subsequence II — Medium
# https://leetcode.com/problems/longest-unequal-adjacent-groups-subsequence-ii/
# Submission 2205987289 — Accepted, Python3
#
# My thinking: dp[i] is the longest valid subsequence ending at
# words[i]. I extend it from any earlier word j with a different
# group, the same length, and Hamming distance exactly 1 — I count
# the differing letters and stop as soon as there is more than one.
# I remember where each best chain came from, then trace back from
# the longest end. Any longest answer is accepted.
from typing import List


class Solution:
    def getWordsInLongestSubsequence(self, words: List[str], groups: List[int]) -> List[str]:
        n = len(words)
        dp = [1] * n
        prev = [-1] * n
        for i in range(n):
            for j in range(i):
                if groups[i] == groups[j]:
                    continue
                if len(words[i]) != len(words[j]):
                    continue
                d = 0
                a, b = words[i], words[j]
                for x, y in zip(a, b):
                    if x != y:
                        d += 1
                        if d > 1:
                            break
                if d == 1 and dp[j] + 1 > dp[i]:
                    dp[i] = dp[j] + 1
                    prev[i] = j
        end = max(range(n), key=lambda i: dp[i])
        res = []
        while end != -1:
            res.append(words[end])
            end = prev[end]
        return res[::-1]
