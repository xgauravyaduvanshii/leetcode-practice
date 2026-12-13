# LeetCode 3922. Minimum Flips to Make Binary String Coherent — Medium
# https://leetcode.com/problems/minimum-flips-to-make-binary-string-coherent/
# Submission 2208902203 — Accepted, Python3 (999/999 testcases)
#
# My thinking: a coherent string has no "011" or "110" as a
# subsequence, and that leaves only four possible shapes. With no
# '1' at all the string is all 0s, and with three or more 1s every
# shape except all 1s contains one of the forbidden subsequences,
# so the shapes are: all 0s, all 1s, exactly one 1 (0* 1 0*), and a
# 1 at each end with only 0s between them (1 0* 1). I price each
# shape by counting how many positions differ from it — for the
# single-1 shape I try the 1 at every position — and take the
# cheapest of the four, which is O(n) time.
class Solution:
    def minFlips(self, s: str) -> int:
        n = len(s)
        ones = s.count("1")
        zeros = n - ones
        best = min(ones, zeros)
        for i, ch in enumerate(s):
            cost = (1 if ch == "0" else 0) + (ones - (1 if ch == "1" else 0))
            best = min(best, cost)
        if n >= 2:
            cost = (1 if s[0] == "0" else 0) + (1 if s[-1] == "0" else 0)
            cost += s[1:-1].count("1")
            best = min(best, cost)
        return best
