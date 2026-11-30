# LeetCode 3192. Minimum Operations to Make Binary Array Elements Equal to One II — Medium
# https://leetcode.com/problems/minimum-operations-to-make-binary-array-elements-equal-to-one-ii/
# Submission 2206759488 — Accepted, Python3
#
# My thinking: an operation flips a whole suffix, so once we
# move past a position it can never be touched again — sweep
# left to right keeping the parity of flips so far. The current
# element's effective value is v XOR flip-parity; if it is 0 we
# must flip here (the only operation that can still fix it),
# toggling the parity for everything to the right. Every flip
# is forced, so the count is minimal.

from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        flips = 0
        ops = 0
        for v in nums:
            if (v ^ (flips & 1)) == 0:
                ops += 1
                flips += 1
        return ops
