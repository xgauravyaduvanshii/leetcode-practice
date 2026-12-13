# LeetCode 3628. Maximum Number of Subsequences After One Inserting — Medium
# https://leetcode.com/problems/maximum-number-of-subsequences-after-one-inserting/
# Submission 2207990524 — Accepted, Python3 (1023/1023)
#
# My thinking: count the "LCT" subsequences already present, then
# work out the best single letter to insert and where. Scanning
# once from the left I keep, for every split position, how many
# L's and how many "LC" subsequences sit before it; scanning once
# from the right I keep how many T's and how many "CT"
# subsequences sit after it. Inserting an L at a split gains the
# "CT" subsequences after it, inserting a C gains (L's before) x
# (T's after), and inserting a T gains the "LC" subsequences
# before it. The answer is the original count plus the largest
# of those three gains over all split positions. O(n) time,
# O(n) extra space for the prefix/suffix counts.
class Solution:
    def numOfSubsequences(self, s: str) -> int:
        n = len(s)
        # prefixL[i] = L's in s[:i]; prefixLC[i] = "LC" subsequences in s[:i].
        prefixL = [0] * (n + 1)
        prefixLC = [0] * (n + 1)
        for i, ch in enumerate(s):
            prefixL[i + 1] = prefixL[i]
            prefixLC[i + 1] = prefixLC[i]
            if ch == "L":
                prefixL[i + 1] += 1
            elif ch == "C":
                prefixLC[i + 1] += prefixL[i]
        # suffixT[i] = T's in s[i:]; suffixCT[i] = "CT" subsequences in s[i:].
        suffixT = [0] * (n + 1)
        suffixCT = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suffixT[i] = suffixT[i + 1]
            suffixCT[i] = suffixCT[i + 1]
            if s[i] == "T":
                suffixT[i] += 1
            elif s[i] == "C":
                suffixCT[i] += suffixT[i + 1]
        # Base count of "LCT" subsequences in the original string.
        base = 0
        l_count = 0
        lc_count = 0
        for ch in s:
            if ch == "L":
                l_count += 1
            elif ch == "C":
                lc_count += l_count
            elif ch == "T":
                base += lc_count
        # Best single insertion over every split position.
        best_gain = 0
        for i in range(n + 1):
            gain = max(suffixCT[i], prefixL[i] * suffixT[i], prefixLC[i])
            if gain > best_gain:
                best_gain = gain
        return base + best_gain
