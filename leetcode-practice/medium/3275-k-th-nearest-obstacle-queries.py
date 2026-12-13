# LeetCode 3275. K-th Nearest Obstacle Queries — Medium
# https://leetcode.com/problems/k-th-nearest-obstacle-queries/
# Submission 2206970271 — Accepted, Python3

# My thinking:
# I only ever need the k smallest distances so far, so I keep them in a
# max-heap of size k (stored negated, since heapq is a min-heap). Each new
# obstacle goes in, and if the heap grows past k I drop the largest. The
# heap top is then the k-th nearest distance, or -1 while fewer than k
# obstacles have arrived.

import heapq
from typing import List


class Solution:
    def resultsArray(self, queries: List[List[int]], k: int) -> List[int]:
        heap = []
        res = []
        for x, y in queries:
            heapq.heappush(heap, -(abs(x) + abs(y)))
            if len(heap) > k:
                heapq.heappop(heap)
            res.append(-heap[0] if len(heap) == k else -1)
        return res
