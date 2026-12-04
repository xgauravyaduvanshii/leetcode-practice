# LeetCode 4039. Sum of Decoded Numbers — Medium
# https://leetcode.com/problems/sum-of-decoded-numbers/
# Submission 2209313053 — Accepted, Python3
#
# My thinking: the last digit of each encoded number is the width,
# and the remaining digits form d. Splitting the decimal string of
# d after the first `width` digits gives x and y, and the decoded
# value is x raised to the power y. I compute each power modulo
# 1e9 + 7 with Python's built-in modular pow and add them up.
class Solution:
    def sumDecoded(self, nums: list[int]) -> int:
        MOD = 10 ** 9 + 7
        total = 0
        for v in nums:
            width = v % 10
            d = v // 10
            s = str(d)
            x = int(s[:width])
            y = int(s[width:])
            total = (total + pow(x, y, MOD)) % MOD
        return total
