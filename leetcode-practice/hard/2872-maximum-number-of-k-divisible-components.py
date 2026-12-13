# LeetCode 2872. Maximum Number of K-Divisible Components — Hard
# https://leetcode.com/problems/maximum-number-of-k-divisible-components/
# Submission 2211261510 — Accepted, Python3
#
# My thinking: I root the tree and work bottom-up with
# subtree sums. Whenever a subtree sum is divisible by k
# I cut it off as one component and stop passing its sum
# upward; every cut is forced, so the greedy count is
# maximal.

from typing import List


class Solution:
    def maxKDivisibleComponents(self, n: int, edges: List[List[int]], values: List[int], k: int) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        parent = [-1] * n
        order = [0]
        parent[0] = -2
        stack = [0]
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if parent[v] == -1:
                    parent[v] = u
                    order.append(v)
                    stack.append(v)
        sub = values[:]
        ans = 0
        for u in reversed(order):
            if sub[u] % k == 0:
                ans += 1
                sub[u] = 0
            p = parent[u]
            if p >= 0:
                sub[p] += sub[u]
        return ans
