# LeetCode 3084. Count Substrings Starting and Ending with Given Character — Medium
# https://leetcode.com/problems/count-substrings-starting-and-ending-with-given-character/
# Submission 2206530272 — Accepted, Python3
#
# My thinking: a substring starts and ends with c exactly when we
# pick its first and last positions among the occurrences of c, with
# the first at or before the last. If c occurs m times, that is the
# number of pairs (i, j) with i <= j — m choices for i times the
# m + 1 - i choices left, which sums to m * (m + 1) / 2.


class Solution:
    def countSubstrings(self, s: str, c: str) -> int:
        m = s.count(c)
        return m * (m + 1) // 2
