# LeetCode 3429. Paint House IV — Medium
# https://leetcode.com/problems/paint-house-iv/
# Submission 2207354278 — Accepted, Python3

# My thinking:
# Houses come in mirror pairs (i, n-1-i), and the two houses of a pair
# must get different colours, just as neighbouring houses must differ.
# I walk the pairs from the outside in, keeping the cheapest cost for
# every colour pair of the current pair. Moving one pair inwards, its
# left colour must differ from the previous pair's left colour (those
# two houses are neighbours) and the same on the right, so each new
# state takes the minimum over the compatible old states. With only 3
# colours there are 6 valid colour pairs, so each step is a tiny 6x6
# transition and the whole run is linear in n.

from typing import List


class Solution:
    def minCost(self, n: int, cost: List[List[int]]) -> int:
        INF = float("inf")
        # dp[a][b]: cheapest cost so far with the outermost pair
        # painted a (left house) and b (right house).
        dp = [[INF] * 3 for _ in range(3)]
        for a in range(3):
            for b in range(3):
                if a != b:
                    dp[a][b] = cost[0][a] + cost[n - 1][b]
        for i in range(1, n // 2):
            j = n - 1 - i
            ndp = [[INF] * 3 for _ in range(3)]
            for a in range(3):
                for b in range(3):
                    if a == b:
                        continue
                    best = INF
                    for c in range(3):
                        if c == a:
                            continue
                        for d in range(3):
                            if d == b or c == d:
                                continue
                            best = min(best, dp[c][d])
                    ndp[a][b] = cost[i][a] + cost[j][b] + best
            dp = ndp
        return min(dp[a][b] for a in range(3) for b in range(3) if a != b)
