# LeetCode 4117. Minimum Range After Sum Operations — Medium
# https://leetcode.com/problems/minimum-range-after-sum-operations/
# Submission 2209510119 — Accepted, Python3
#
# My thinking: sort the three numbers as x <= y <= z. Doing nothing
# leaves range z - x. The only useful operation is replacing the
# largest, z, by x + y, which gives {x, y, x + y} with range y; every
# other replacement only grows the range, and further operations
# cannot improve on y. So the answer is min(z - x, y).
class Solution:
    def minRange(self, a: int, b: int, c: int) -> int:
        x, y, z = sorted((a, b, c))
        return min(z - x, y)
