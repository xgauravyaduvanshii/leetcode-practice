# LeetCode 3604. Minimum Time to Reach Destination in Directed Graph — Medium
# https://leetcode.com/problems/minimum-time-to-reach-destination-in-directed-graph/
# Submission 2207871045 — Accepted, Python3 (530/530)
#
# My thinking: this is Dijkstra over arrival times. An edge
# [u, v, start, end] can only be departed on at a time t with
# start <= t <= end, so from arrival time t at u I depart at
# max(t, start) — waiting at u until the edge opens — and arrive
# at v at depart + 1. If t > end the edge is already closed and
# can never be used from this arrival. Arriving earlier can
# never hurt: every later departure arrives no earlier (the
# FIFO property), so the first time the destination is popped
# from the min-heap its time is minimal. If the heap empties
# first, the destination is unreachable. O((n + e) log n) time.
import heapq
from typing import List


class Solution:
    def minTime(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u, v, start, end in edges:
            adj[u].append((v, start, end))
        INF = float("inf")
        dist = [INF] * n
        dist[0] = 0
        heap = [(0, 0)]
        while heap:
            t, u = heapq.heappop(heap)
            if t > dist[u]:
                continue
            if u == n - 1:
                return t
            for v, start, end in adj[u]:
                if t > end:
                    continue
                arrival = max(t, start) + 1
                if arrival < dist[v]:
                    dist[v] = arrival
                    heapq.heappush(heap, (arrival, v))
        return -1
