# LeetCode 3650. Minimum Cost Path with Edge Reversals — Medium
# https://leetcode.com/problems/minimum-cost-path-with-edge-reversals/
# Submission 2208030803 — Accepted, Python3 (699/699)
#
# My thinking: each node has a switch that can be used at most
# once, and using it turns one incoming edge v -> u into the
# outgoing edge u -> v at twice the cost, for a single move.
# So I build an augmented graph with both kinds of edges: every
# original directed edge (u -> v, cost w) plus a reversed edge
# (v -> u, cost 2w) for the same pair. A shortest path in this
# graph visits each node at most once (all costs are positive),
# so no node's switch is ever used twice along it, and the
# once-per-node limit is never violated. Then the answer is just
# Dijkstra from node 0 to node n - 1, or -1 if node n - 1 is
# unreachable. O((n + m) log n) time, O(n + m) extra space.
import heapq


class Solution:
    def minCost(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, 2 * w))
        INF = 10 ** 18
        dist = [INF] * n
        dist[0] = 0
        heap = [(0, 0)]
        while heap:
            d, u = heapq.heappop(heap)
            if d != dist[u]:
                continue
            if u == n - 1:
                return d
            for v, w in graph[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(heap, (nd, v))
        return -1
