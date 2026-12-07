# LeetCode 2973. Find Number of Coins to Place in Tree Nodes — Hard
# https://leetcode.com/problems/find-number-of-coins-to-place-in-tree-nodes/
# Submission 2211392923 — Accepted, Python3
#
# My thinking: each subtree only needs its two smallest and
# three largest costs, because the best product of three
# always uses extremes. I merge those five values up the
# tree and take the best triple when the subtree has 3+ nodes.

from typing import List


class Solution:
    def placedCoins(self, edges: List[List[int]], cost: List[int]) -> List[int]:
        n = len(cost)
        graph = [[] for _ in range(n)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        parent = [-1] * n
        parent[0] = -2
        order = []
        stack = [0]
        while stack:
            u = stack.pop()
            order.append(u)
            for v in graph[u]:
                if parent[v] == -1:
                    parent[v] = u
                    stack.append(v)
        values = [None] * n
        size = [0] * n
        coin = [1] * n
        for u in reversed(order):
            merged = [cost[u]]
            total = 1
            for v in graph[u]:
                if parent[v] == u:
                    merged.extend(values[v])
                    total += size[v]
            merged.sort()
            if len(merged) > 5:
                merged = merged[:2] + merged[-3:]
            values[u] = merged
            size[u] = total
            if total >= 3:
                best = max(merged[0] * merged[1] * merged[-1], merged[-1] * merged[-2] * merged[-3])
                coin[u] = best if best > 0 else 0
        return coin
