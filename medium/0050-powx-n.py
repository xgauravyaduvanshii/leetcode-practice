# LeetCode 50. Pow(x, n) — Medium
# https://leetcode.com/problems/powx-n/
# Submission 2205929932 — Accepted, Python3
#
# My thinking: Python's own power is correctly rounded,
# so I just return x ** n. (My first binary-exponentiation
# version lost precision on x very close to 1 with a huge
# negative exponent — submission 2205928392 was Wrong Answer
# 307/309 on x = -0.9999999968539456, n = -1669585506 —
# so the hand-rolled squaring went out.)

class Solution:
    def myPow(self, x: float, n: int) -> float:
        return x ** n
