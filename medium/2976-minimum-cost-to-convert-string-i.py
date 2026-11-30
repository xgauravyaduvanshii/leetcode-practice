# LeetCode 2976. Minimum Cost to Convert String I — Medium
# https://leetcode.com/problems/minimum-cost-to-convert-string-i/
# Submission 2206258977 — Accepted, Python3
#
# My thinking: converting one letter to another can go through
# intermediate letters, so the cheapest price for every letter pair
# is a shortest path in a 26-node graph. I run Floyd-Warshall over
# the 26 letters once, then each position of the string costs the
# cheapest price from its source letter to its target letter; if
# any letter pair has no path, the whole conversion is impossible
# and I return -1.

from typing import List


class Solution:
    def minimumCost(self, source: str, target: str, original: List[str], changed: List[str], cost: List[int]) -> int:
        INF = 10 ** 18
        dist = [[INF] * 26 for _ in range(26)]
        for i in range(26):
            dist[i][i] = 0
        for o, c, w in zip(original, changed, cost):
            u, v = ord(o) - 97, ord(c) - 97
            if w < dist[u][v]:
                dist[u][v] = w
        for k in range(26):
            dk = dist[k]
            for i in range(26):
                dik = dist[i][k]
                if dik == INF:
                    continue
                di = dist[i]
                for j in range(26):
                    nd = dik + dk[j]
                    if nd < di[j]:
                        di[j] = nd
        total = 0
        for s, t in zip(source, target):
            if s == t:
                continue
            d = dist[ord(s) - 97][ord(t) - 97]
            if d >= INF:
                return -1
            total += d
        return total
