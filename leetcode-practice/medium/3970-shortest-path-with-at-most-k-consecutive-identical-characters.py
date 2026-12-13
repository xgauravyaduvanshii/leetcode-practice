# LeetCode 3970. Shortest Path With At Most K Consecutive Identical Characters — Medium
# https://leetcode.com/problems/shortest-path-with-at-most-k-consecutive-identical-characters/
# Submission 2209110175 — Accepted, Python3
#
# My thinking: the path's label string must never contain more than k
# identical characters in a row, so the state has to remember how
# long the current run of identical characters is: Dijkstra over
# (node, run). An edge to a different label resets the run to 1, an
# edge to the same label extends it by 1 (only while run < k). The
# first time any state at a node is popped it holds the shortest
# distance to that node, so the different-label edges out of a node
# only ever need relaxing once — the reset_done flag does that. The
# target is reached at the first pop of any of its states.
from typing import List
import heapq


class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], labels: str, k: int) -> int:
        if n == 1:
            return 0
        lab = labels.encode()
        same = [[] for _ in range(n)]
        diff = [[] for _ in range(n)]
        for u, v, w in edges:
            if lab[u] == lab[v]:
                same[u].append((v, w))
            else:
                diff[u].append((v, w))
        INF = float('inf')
        K = k + 1
        dist = [INF] * (n * K)
        dist[1] = 0
        heap = [(0, 0, 1)]
        heappush = heapq.heappush
        heappop = heapq.heappop
        reset_done = bytearray(n)
        target = n - 1
        while heap:
            d, u, r = heappop(heap)
            if d != dist[u * K + r]:
                continue
            if u == target:
                return d
            if not reset_done[u]:
                reset_done[u] = 1
                for v, w in diff[u]:
                    nd = d + w
                    idx = v * K + 1
                    if nd < dist[idx]:
                        dist[idx] = nd
                        heappush(heap, (nd, v, 1))
            if r < k:
                nr = r + 1
                for v, w in same[u]:
                    nd = d + w
                    idx = v * K + nr
                    if nd < dist[idx]:
                        dist[idx] = nd
                        heappush(heap, (nd, v, nr))
        return -1
