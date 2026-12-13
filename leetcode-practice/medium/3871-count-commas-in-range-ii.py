# LeetCode 3871. Count Commas in Range II — Medium
# https://leetcode.com/problems/count-commas-in-range-ii/
# Submission 2208832527 — Accepted, Python3 (1100/1100)
#
# My thinking: a number with 4 to 6 digits carries 1 comma, 7 to 9
# digits carry 2, 10 to 12 carry 3, and so on — the comma count is
# (digits - 1) // 3. I walk the digit-length groups from 1 upwards,
# count how many numbers of that group fall inside [1, n], and add
# group size times its comma count.
class Solution:
    def countCommas(self, n: int) -> int:
        total = 0
        digits = 1
        start = 1
        while start <= n:
            end = min(n, start * 10 - 1)
            commas = (digits - 1) // 3
            total += (end - start + 1) * commas
            start *= 10
            digits += 1
        return total
