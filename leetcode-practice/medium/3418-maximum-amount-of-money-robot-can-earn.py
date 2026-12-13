# LeetCode 3418. Maximum Amount of Money Robot Can Earn — Medium
# https://leetcode.com/problems/maximum-amount-of-money-robot-can-earn/
# Submission 2207327784 — Accepted, Python3

# My thinking:
# The robot only moves right or down, so the best profit on reaching a
# cell depends only on the best profits of the cell above and the cell
# to the left — plus how many of the two neutralizations have been used
# so far. I keep a DP over (cell, neutralizations used): a non-negative
# cell just adds its coins, while a robber cell offers two choices, pay
# the loss, or spend one neutralization (when one is left) and take 0
# from that cell instead. Only two rows are needed because each row
# looks only at the row above and the cell to its left. The answer is
# the best of the three neutralization counts at the bottom-right cell.

from typing import List


class Solution:
    def maximumAmount(self, coins: List[List[int]]) -> int:
        NEG = -10**18
        m, n = len(coins), len(coins[0])
        prev = [[NEG] * 3 for _ in range(n)]
        for i in range(m):
            cur = [[NEG] * 3 for _ in range(n)]
            for j in range(n):
                v = coins[i][j]
                for t in range(3):
                    best = NEG
                    if i == 0 and j == 0:
                        best = 0
                    else:
                        if i > 0:
                            best = max(best, prev[j][t])
                        if j > 0:
                            best = max(best, cur[j - 1][t])
                    if best == NEG:
                        continue
                    if v >= 0:
                        cur[j][t] = best + v
                    else:
                        # Pay the robber.
                        cur[j][t] = best + v
                        # Or neutralize this robber, using one charge.
                        if t > 0:
                            best2 = NEG
                            if i == 0 and j == 0:
                                best2 = 0
                            else:
                                if i > 0:
                                    best2 = max(best2, prev[j][t - 1])
                                if j > 0:
                                    best2 = max(best2, cur[j - 1][t - 1])
                            if best2 != NEG:
                                cur[j][t] = max(cur[j][t], best2)
            prev = cur
        return max(prev[n - 1])
