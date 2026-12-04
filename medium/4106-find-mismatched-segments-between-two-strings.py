# LeetCode 4106. Find Mismatched Segments Between Two Strings — Medium
# https://leetcode.com/problems/find-mismatched-segments-between-two-strings/
# Submission 2209493767 — Accepted, Python3
#
# My thinking: I walk both strings together and cut out each maximal
# run of indices where the characters differ; each run gives one
# [sub1, sub2] pair, in order.
class Solution:
    def findMismatchedSegments(self, s1: str, s2: str) -> list[list[str]]:
        res = []
        i = 0
        n = len(s1)
        while i < n:
            if s1[i] == s2[i]:
                i += 1
                continue
            j = i
            while j < n and s1[j] != s2[j]:
                j += 1
            res.append([s1[i:j], s2[i:j]])
            i = j
        return res
