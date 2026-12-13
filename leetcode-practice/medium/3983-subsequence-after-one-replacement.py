# LeetCode 3983. Subsequence After One Replacement — Medium
# https://leetcode.com/problems/subsequence-after-one-replacement/
# Submission 2209141133 — Accepted, Python3
#
# My thinking: first I check whether s is already a subsequence of
# t. If not, one replacement lets me skip exactly one character of
# s, so I need a split point: some prefix of s matched as a
# subsequence ending before some position, and the rest of s matched
# starting after it. I precompute pref[i], the earliest end in t of
# matching s[:i], by scanning t once from the left, and pos[i], the
# latest start in t of matching s[i:], by scanning once from the
# right. Then for each split i the replacement works exactly when
# pref[i] < pos[i + 1], because the two matched halves do not
# overlap and the skipped character sits between them.
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        pref = [-1] * (n + 1)
        pref[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            j += 1
            pref[i + 1] = j
        if pref[n] != -1:
            return True
        pos = [-1] * (n + 1)
        pos[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            pos[i] = j
            j -= 1
        for i in range(n):
            if pref[i] != -1 and pos[i + 1] != -1 and pref[i] < pos[i + 1]:
                return True
        return False
