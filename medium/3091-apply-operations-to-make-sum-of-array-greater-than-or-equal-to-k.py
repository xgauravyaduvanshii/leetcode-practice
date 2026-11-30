# LeetCode 3091. Apply Operations to Make Sum of Array Greater Than or Equal to K — Medium
# https://leetcode.com/problems/apply-operations-to-make-sum-of-array-greater-than-or-equal-to-k/
# Submission 2206558744 — Accepted, Python3
#
# My thinking: start from [1]. The cheapest plan is to first grow
# one element up to some value x (x - 1 increments), then copy it
# until the sum reaches k — each copy adds x, and we already own
# one copy, so ceil(k / x) - 1 more copies are needed. Try every
# x from 1 to k and take the minimum total; growing past k never
# helps because one copy of k already reaches the target.


class Solution:
    def minOperations(self, k: int) -> int:
        return min(
            x - 1 + max(0, (k + x - 1) // x - 1) for x in range(1, k + 1)
        )
