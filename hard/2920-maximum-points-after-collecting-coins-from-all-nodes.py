# LeetCode 2920. Maximum Points After Collecting Coins From All Nodes — Hard
# https://leetcode.com/problems/maximum-points-after-collecting-coins-from-all-nodes/
# Submission 2211270793 — Accepted, Python3
#
# My thinking: I work bottom-up with a DP over how many
# times the coins on the path were halved. At each node
# I either take the coins minus k, or halve them and let
# the children decide with one more halving; fifteen
# halvings are enough because the coins shrink to zero.

from typing import List


class Solution:
    def maximumPoints(self, edges: List[List[int]], coins: List[int], k: int) -> int:
        n = len(coins)
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        parent = [-1] * n
        parent[0] = -2
        order = []
        stack = [0]
        while stack:
            u = stack.pop()
            order.append(u)
            for v in adj[u]:
                if parent[v] == -1:
                    parent[v] = u
                    stack.append(v)
        dp = [None] * n
        for u in reversed(order):
            child_sum = [0] * 16
            for v in adj[u]:
                if parent[v] == u:
                    d = dp[v]
                    for t in range(15):
                        child_sum[t] += d[t]
                    dp[v] = None
            c = coins[u]
            cur = [0] * 15
            for t in range(14, -1, -1):
                v1 = (c >> t) - k + child_sum[t]
                nxt = child_sum[t + 1] if t + 1 < 15 else 0
                v2 = (c >> (t + 1)) + nxt
                cur[t] = v1 if v1 >= v2 else v2
            dp[u] = cur
        return dp[0][0]
