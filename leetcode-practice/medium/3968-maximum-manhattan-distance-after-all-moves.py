# LeetCode 3968. Maximum Manhattan Distance After All Moves — Medium
# https://leetcode.com/problems/maximum-manhattan-distance-after-all-moves/
# Submission 2208993365 — Accepted, Python3 (700/700 testcases)
#
# My thinking: the fixed moves decide where I end up — R minus L
# on the x axis, U minus D on the y axis. Each '_' can be replaced
# by any direction, and I can always point it so it pushes me one
# step further from the origin along the axis I am already on (or
# start a new axis when I am at zero), so every '_' adds exactly
# one to the Manhattan distance. The answer is therefore the
# absolute x displacement plus the absolute y displacement plus
# the number of '_' moves.
class Solution:
    def maxDistance(self, moves: str) -> int:
        x = moves.count('R') - moves.count('L')
        y = moves.count('U') - moves.count('D')
        return abs(x) + abs(y) + moves.count('_')
