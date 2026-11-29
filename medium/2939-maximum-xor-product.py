# LeetCode 2939. Maximum Xor Product — Medium
# https://leetcode.com/problems/maximum-xor-product/
# Submission 2206046706 — Accepted, Python3
#
# My thinking: I build the two results bit by bit from the top
# down, choosing x's bits below n freely. Where a and b have the
# same bit, setting both result bits to 1 is always best. Where
# they differ, exactly one result gets the 1 — I give it to
# whichever partial result is smaller so far, keeping the two
# numbers balanced and their product as large as possible. Bits at
# or above n are fixed by a and b themselves. The answer is the
# product modulo 1e9+7.
class Solution:
    def maximumXorProduct(self, a: int, b: int, n: int) -> int:
        MOD = 10 ** 9 + 7
        A = 0
        B = 0
        for i in range(49, -1, -1):
            abit = (a >> i) & 1
            bbit = (b >> i) & 1
            if i >= n:
                abit2, bbit2 = abit, bbit
            elif abit == bbit:
                abit2, bbit2 = 1, 1
            elif A < B:
                abit2, bbit2 = 1, 0
            else:
                abit2, bbit2 = 0, 1
            A = (A << 1) | abit2
            B = (B << 1) | bbit2
        return (A % MOD) * (B % MOD) % MOD
