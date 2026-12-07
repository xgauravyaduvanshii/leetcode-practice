# LeetCode 2977. Minimum Cost to Convert String II — Hard
# https://leetcode.com/problems/minimum-cost-to-convert-string-ii/
# Submission 2211394140 — Accepted, Python3
#
# My thinking: first I run Dijkstra from every distinct
# original string to learn the cheapest conversion to each
# changed string. Then a DP over the source string either
# keeps a matching character for free or pays the cheapest
# conversion of a matching original block.

import heapq
from collections import defaultdict
from typing import List


class Solution:
    def minimumCost(self, source: str, target: str, original: List[str], changed: List[str], cost: List[int]) -> int:
        graph = defaultdict(list)
        for o, c, w in zip(original, changed, cost):
            graph[o].append((c, w))
        dist = {}
        for start in set(original):
            best = {start: 0}
            heap = [(0, start)]
            while heap:
                d, u = heapq.heappop(heap)
                if d != best[u]:
                    continue
                for v, w in graph[u]:
                    nd = d + w
                    if v not in best or nd < best[v]:
                        best[v] = nd
                        heapq.heappush(heap, (nd, v))
            dist[start] = best
        n = len(source)
        INF = float('inf')
        dp = [INF] * (n + 1)
        dp[0] = 0
        originals = list(dist.keys())
        for i in range(n):
            if dp[i] == INF:
                continue
            if source[i] == target[i]:
                dp[i + 1] = min(dp[i + 1], dp[i])
            for o in originals:
                length = len(o)
                if i + length <= n and source[i:i + length] == o:
                    for c, d in dist[o].items():
                        if len(c) == length and target[i:i + length] == c:
                            dp[i + length] = min(dp[i + length], dp[i] + d)
        return -1 if dp[n] == INF else dp[n]
