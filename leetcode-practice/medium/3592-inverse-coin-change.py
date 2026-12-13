# LeetCode 3592. Inverse Coin Change — Medium
# https://leetcode.com/problems/inverse-coin-change/
# Submission 2207850603 — Accepted, Python3 (718/718)
#
# My thinking: ways[s] counts how many ways amount s can be made
# with the coins found so far, starting from ways[0] = 1 and no
# coins. I consider the amounts in increasing order. A coin larger
# than c can never help make amount c, so by the time I reach c,
# ways[c] is already final for the coins found so far. If it equals
# numWays[c - 1] there is no coin of value c; if it is exactly one
# short, c must be a coin — adding it raises ways[c] by ways[0] = 1
# to the target, and I fold it into the unbounded-knapsack counts
# for all larger amounts. Any other gap is impossible, because no
# later coin can change ways[c] and no single coin can close a gap
# bigger than one. O(n^2) time, O(n) space.
from typing import List


class Solution:
    def findCoins(self, numWays: List[int]) -> List[int]:
        n = len(numWays)
        ways = [0] * (n + 1)
        ways[0] = 1
        coins = []
        for c in range(1, n + 1):
            target = numWays[c - 1]
            if ways[c] == target:
                continue
            if ways[c] + 1 == target:
                coins.append(c)
                for s in range(c, n + 1):
                    ways[s] += ways[s - c]
                continue
            return []
        return coins
