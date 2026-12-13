# LeetCode 3790. Smallest All-Ones Multiple — Medium
# https://leetcode.com/problems/smallest-all-ones-multiple/
# Submission 2208546338 — Accepted, Python3 (1000/1000)
#
# My thinking: when building 1, 11, 111, ... only the remainder mod k
# matters, not the huge number itself. There are only k possible
# remainders, so if a remainder repeats before reaching 0, the
# sequence cycles forever and no all-ones multiple exists. I track
# seen remainders, extend each step by rem * 10 + 1 (mod k), and count
# the digits until the remainder hits 0.
class Solution:
    def minAllOneMultiple(self, k: int) -> int:
        rem = 1 % k
        length = 1
        seen = {rem}
        while rem != 0:
            rem = (rem * 10 + 1) % k
            length += 1
            if rem in seen:
                return -1
            seen.add(rem)
        return length
