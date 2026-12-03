# LeetCode 3776. Minimum Moves to Balance Circular Array — Medium
# https://leetcode.com/problems/minimum-moves-to-balance-circular-array/
# Submission 2208438183 — Accepted, Python3 (1014/1014)
#
# My thinking: there is at most one negative spot, so the whole job
# is feeding exactly that deficit from the positive spots. Moving
# one unit across one edge costs one move, so on a circle the
# cheapest route from a donor is the shorter of the two arcs. I
# take from the nearest donors first — any unit taken from a
# farther donor could be swapped for a nearer one without costing
# more — and if the total balance is negative, or the donors cannot
# cover the deficit, the answer is -1.
from typing import List


class Solution:
    def minMoves(self, balance: List[int]) -> int:
        n = len(balance)
        if sum(balance) < 0:
            return -1
        neg = -1
        for i, v in enumerate(balance):
            if v < 0:
                neg = i
                break
        if neg == -1:
            return 0
        need = -balance[neg]
        donors = []
        for i, v in enumerate(balance):
            if v > 0:
                d = abs(i - neg)
                d = min(d, n - d)
                donors.append((d, v))
        donors.sort()
        cost = 0
        for d, v in donors:
            take = min(need, v)
            cost += take * d
            need -= take
            if need == 0:
                break
        return cost if need == 0 else -1
