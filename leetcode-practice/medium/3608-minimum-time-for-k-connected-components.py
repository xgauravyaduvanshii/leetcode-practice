# LeetCode 3608. Minimum Time for K Connected Components — Medium
# https://leetcode.com/problems/minimum-time-for-k-connected-components/
# Submission 2207874801 — Accepted, Python3 (587/587)
#
# My thinking: removing edges with time <= t leaves exactly the
# edges with time > t, so the component count is non-decreasing
# in t and only changes at edge times. I work backwards: sort
# the edges by time descending and add them back group by group
# with a union-find. Before adding the group with time T, the
# DSU holds precisely the edges with time > T, so its component
# count is the count at time T — if it is already >= k, T is a
# candidate, and later (smaller) T groups overwrite it, leaving
# the smallest such T. After all groups are added the DSU is the
# full graph, whose count is the count at time 0: if that is
# already >= k the answer is 0. A candidate always exists when
# the full-graph count is < k, because before the largest-time
# group is added the DSU is empty and the count is n >= k.
# O(e log e) time for the sort, O(e * alpha(n)) union-find work.
from typing import List


class Solution:
    def minTime(self, n: int, edges: List[List[int]], k: int) -> int:
        parent = list(range(n))
        size = [1] * n
        components = n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            nonlocal components
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
            components -= 1

        edges.sort(key=lambda e: -e[2])
        ans = None
        i = 0
        while i < len(edges):
            t = edges[i][2]
            if components >= k:
                ans = t
            while i < len(edges) and edges[i][2] == t:
                union(edges[i][0], edges[i][1])
                i += 1
        if components >= k:
            return 0
        return ans
