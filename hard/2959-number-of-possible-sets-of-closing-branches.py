# LeetCode 2959. Number of Possible Sets of Closing Branches — Hard
# https://leetcode.com/problems/number-of-possible-sets-of-closing-branches/
# Submission 2211387921 — Accepted, Python3
#
# My thinking: n is at most 10, so I try every subset of
# branches to keep. For each subset I run Floyd-Warshall on
# its distances and keep the subset only when every pair is
# within maxDistance. The empty subset always counts.

from typing import List


class Solution:
    def numberOfSets(self, n: int, maxDistance: int, roads: List[List[int]]) -> int:
        INF = float('inf')
        dist = [[INF] * n for _ in range(n)]
        for i in range(n):
            dist[i][i] = 0
        for u, v, w in roads:
            if w < dist[u][v]:
                dist[u][v] = w
                dist[v][u] = w
        count = 0
        for mask in range(1 << n):
            nodes = [i for i in range(n) if mask >> i & 1]
            m = len(nodes)
            d = [[dist[i][j] for j in nodes] for i in nodes]
            for k in range(m):
                for i in range(m):
                    for j in range(m):
                        if d[i][k] + d[k][j] < d[i][j]:
                            d[i][j] = d[i][k] + d[k][j]
            valid = True
            for i in range(m):
                for j in range(m):
                    if d[i][j] > maxDistance:
                        valid = False
                        break
                if not valid:
                    break
            if valid:
                count += 1
        return count
