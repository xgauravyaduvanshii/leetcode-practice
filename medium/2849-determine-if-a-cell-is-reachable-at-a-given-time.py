# LeetCode 2849. Determine if a Cell Is Reachable at a Given Time — Medium
# https://leetcode.com/problems/determine-if-a-cell-is-reachable-at-a-given-time/
# Submission 2211417342 — Accepted, Python3
#
# My thinking: the Chebyshev distance is the minimum time
# needed, and extra seconds can be wasted by moving back
# and forth — except when start equals end and t is exactly
# 1, because then I must leave and cannot return in one move.

class Solution:
    def isReachableAtTime(self, sx: int, sy: int, fx: int, fy: int, t: int) -> bool:
        dx = abs(sx - fx)
        dy = abs(sy - fy)
        distance = max(dx, dy)
        if distance == 0:
            return t != 1
        return distance <= t
