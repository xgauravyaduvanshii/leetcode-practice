# LeetCode 2751. Robot Collisions — Hard
# https://leetcode.com/problems/robot-collisions/
# Submission 2211234313 — Accepted, Python3
#
# My thinking: I sort the robots by position and sweep
# left to right with a stack of right-movers. A left-
# mover fights the nearest right-mover: equal health
# removes both, the stronger loses one health, and the
# weaker is removed. Survivors are reported in input
# order.

from typing import List


class Solution:
    def survivedRobotsHealths(self, positions: List[int], healths: List[int], directions: str) -> List[int]:
        n = len(positions)
        robots = []
        for i in range(n):
            robots.append([positions[i], healths[i], directions[i], i])
        robots.sort()
        stack = []
        for p, h, d, i in robots:
            if d == 'R':
                stack.append([p, h, d, i])
            else:
                while stack and stack[-1][2] == 'R' and h > 0:
                    if stack[-1][1] == h:
                        stack.pop()
                        h = 0
                        break
                    elif stack[-1][1] > h:
                        stack[-1][1] -= 1
                        h = 0
                        break
                    else:
                        stack.pop()
                        h -= 1
                if h > 0:
                    stack.append([p, h, d, i])
        ans = [0] * n
        for p, h, d, i in stack:
            ans[i] = h
        return [x for x in ans if x > 0]
