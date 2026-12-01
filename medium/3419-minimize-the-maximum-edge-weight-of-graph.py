# LeetCode 3419. Minimize the Maximum Edge Weight of Graph — Medium
# https://leetcode.com/problems/minimize-the-maximum-edge-weight-of-graph/
# Submission 2207334313 — Accepted, Python3

# My thinking:
# The threshold condition looks restrictive, but it is not: threshold
# is at least 1, so once every node can reach node 0 I can keep exactly
# one outgoing edge per node — the first step of a shortest path to 0 —
# and every node ends up with out-degree 1, which satisfies any
# threshold. So the only real condition is reachability: a weight limit
# W works exactly when every node reaches node 0 using only edges of
# weight at most W, which I test with a reverse BFS from node 0. That
# condition is monotone in W (a larger limit only adds edges), so I
# binary-search the smallest working W. If even the largest weight
# 10^6 fails, the answer is -1.

from typing import List


class Solution:
    def minMaxWeight(self, n: int, edges: List[List[int]], threshold: int) -> int:
        def feasible(w: int) -> bool:
            rev = [[] for _ in range(n)]
            for a, b, wt in edges:
                if wt <= w:
                    rev[b].append(a)
            seen = [False] * n
            seen[0] = True
            stack = [0]
            while stack:
                u = stack.pop()
                for v in rev[u]:
                    if not seen[v]:
                        seen[v] = True
                        stack.append(v)
            return all(seen)

        if not feasible(10**6):
            return -1
        lo, hi = 1, 10**6
        while lo < hi:
            mid = (lo + hi) // 2
            if feasible(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
