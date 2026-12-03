# LeetCode 3825. Longest Strictly Increasing Subsequence With Non-Zero Bitwise AND — Medium
# https://leetcode.com/problems/longest-strictly-increasing-subsequence-with-non-zero-bitwise-and/
# Submission 2208584562 — Accepted, Python3 (1016/1016)
#
# My thinking: the AND of a subsequence is non-zero exactly when
# some bit is set in every element of it. So I try each of the 31
# bit positions in turn: among the numbers that have that bit set,
# the longest strictly increasing subsequence is just the classic
# patience-sorting LIS (bisect on tails), because every element in
# that filtered list shares the bit and the AND stays non-zero.
# The best LIS over all 31 bits is the answer.
from bisect import bisect_left
from typing import List

class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        ans = 0
        for b in range(31):
            mask = 1 << b
            tails = []
            for x in nums:
                if x & mask:
                    i = bisect_left(tails, x)
                    if i == len(tails):
                        tails.append(x)
                    else:
                        tails[i] = x
            ans = max(ans, len(tails))
        return ans
