# LeetCode 2846. Minimum Edge Weight Equilibrium Queries in a Tree — Hard
# https://leetcode.com/problems/minimum-edge-weight-equilibrium-queries-in-a-tree/
# Submission 2211254976 — Accepted, Python3
#
# My thinking: I use binary-lifting LCA plus, for every
# node, the count of each edge weight on its root path.
# On a query path the most frequent weight stays
# untouched and every other edge needs one change, so
# the answer is the path length minus that largest
# count.

from typing import List


class Solution:
    def minOperationsQueries(self, n: int, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(n)]
        for u, v, w in edges:
            adj[u].append((v, w))
            adj[v].append((u, w))
        LOG = 15
        up = [[0] * n for _ in range(LOG)]
        depth = [0] * n
        pref = [[0] * 27 for _ in range(n)]
        parent = [-1] * n
        parent[0] = 0
        stack = [0]
        order = [0]
        while stack:
            u = stack.pop()
            for v, w in adj[u]:
                if v == parent[u]:
                    continue
                parent[v] = u
                depth[v] = depth[u] + 1
                up[0][v] = u
                pref[v] = pref[u][:]
                pref[v][w] += 1
                stack.append(v)
        for j in range(1, LOG):
            uj = up[j]
            ujm = up[j - 1]
            for v in range(n):
                uj[v] = ujm[ujm[v]]
        def lca(a, b):
            if depth[a] < depth[b]:
                a, b = b, a
            diff = depth[a] - depth[b]
            bit = 0
            while diff:
                if diff & 1:
                    a = up[bit][a]
                diff >>= 1
                bit += 1
            if a == b:
                return a
            for j in range(LOG - 1, -1, -1):
                if up[j][a] != up[j][b]:
                    a = up[j][a]
                    b = up[j][b]
            return up[0][a]
        ans = []
        for a, b in queries:
            w = lca(a, b)
            total = depth[a] + depth[b] - 2 * depth[w]
            pa, pb, pw = pref[a], pref[b], pref[w]
            best = 0
            for x in range(1, 27):
                c = pa[x] + pb[x] - 2 * pw[x]
                if c > best:
                    best = c
            ans.append(total - best)
        return ans
