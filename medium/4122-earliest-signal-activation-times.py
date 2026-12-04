# LeetCode 4122. Earliest Signal Activation Times — Medium
# https://leetcode.com/problems/earliest-signal-activation-times/
# Submission 2209523032 — Accepted, Python3
#
# My thinking: node 0 is active at time 0. I push every signal into
# a min-heap by arrival time and process them in order: each arrival
# counts toward its target, because there is at most one edge per
# ordered pair, so arrivals come from distinct neighbours. When a
# node's count reaches its required number, that arrival time is its
# earliest activation time, and it immediately sends its own signals.
# Nodes that never reach their count stay -1.
import heapq


class Solution:
    def earliestActivationTimes(self, n: int, edges: list[list[int]], requiredSignals: list[int]) -> list[int]:
        adj = [[] for _ in range(n)]
        for u, v, d in edges:
            adj[u].append((v, d))
        ans = [-1] * n
        ans[0] = 0
        active = [False] * n
        active[0] = True
        cnt = [0] * n
        heap = []
        for v, d in adj[0]:
            heapq.heappush(heap, (d, v))
        while heap:
            t, v = heapq.heappop(heap)
            if active[v]:
                continue
            cnt[v] += 1
            if cnt[v] == requiredSignals[v]:
                active[v] = True
                ans[v] = t
                for w, d in adj[v]:
                    heapq.heappush(heap, (t + d, w))
        return ans
