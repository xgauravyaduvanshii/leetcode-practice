# LeetCode 3133. Minimum Array End — Medium
# https://leetcode.com/problems/minimum-array-end/
# Submission 2206721174 — Accepted, Python3
#
# My thinking: the answer must keep every 1-bit of x, and its
# zero-bit positions are free. The n numbers from x upward that
# keep x's bits are exactly the ones formed by writing the bits
# of n - 1 into x's zero positions, lowest first — so walk the
# bit positions, and whenever x has a 0 there, take the next bit
# of n - 1 into the answer. The (n - 1) bits run out exactly at
# the smallest possible maximum.


class Solution:
    def minEnd(self, n: int, x: int) -> int:
        ans = x
        m = n - 1
        pos = 0
        while m:
            if ((x >> pos) & 1) == 0:
                if m & 1:
                    ans |= 1 << pos
                m >>= 1
            pos += 1
        return ans
