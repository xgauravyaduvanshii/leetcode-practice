# LeetCode 3223. Minimum Length of String After Operations — Medium
# https://leetcode.com/problems/minimum-length-of-string-after-operations/
# Submission 2206819484 — Accepted, Python3
#
# My thinking: each operation deletes two copies of one letter and
# needs a third copy of the same letter as the centre, so a letter
# with count c can only shrink while c >= 3, by 2 at a time. An odd
# count therefore ends at 1 and an even count at 2; counts of 1 or
# 2 cannot move at all. Letters are independent, so the answer is
# the sum of those final counts.

from collections import Counter


class Solution:
    def minimumLength(self, s: str) -> int:
        ans = 0
        for c in Counter(s).values():
            if c < 3:
                ans += c
            elif c % 2 == 1:
                ans += 1
            else:
                ans += 2
        return ans
