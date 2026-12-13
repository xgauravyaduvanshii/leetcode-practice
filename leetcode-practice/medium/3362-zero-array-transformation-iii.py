# LeetCode 3362. Zero Array Transformation III — Medium
# https://leetcode.com/problems/zero-array-transformation-iii/
# Submission 2207242227 — Accepted, Python3

# My thinking:
# A query can knock 1 off every index inside its range, and it can do
# that independently at each index, so at position i what matters is
# simply how many chosen queries cover i — I need at least nums[i] of
# them. I sweep left to right, keeping the queries that start at or
# before i in a max-heap keyed by right end. Whenever the coverage so
# far is short of nums[i], I spend the query that reaches furthest to
# the right, because it helps the most positions still ahead; a query
# that ends before i is useless and gets dropped. If the heap runs dry
# while I am still short, no set of queries can zero the array. Every
# query I spend is one I cannot remove, so the answer is the total
# number of queries minus the number spent.

import heapq
from typing import List


class Solution:
    def maxRemoval(self, nums: List[int], queries: List[List[int]]) -> int:
        queries.sort(key=lambda q: q[0])
        n = len(nums)
        # diff[r + 1] -= 1 when a query ending at r is spent, so the
        # running coverage drops back once we pass its right end.
        diff = [0] * (n + 1)
        heap = []  # max-heap of right ends, stored negated
        used = 0
        cover = 0
        qi = 0
        for i in range(n):
            cover += diff[i]
            while qi < len(queries) and queries[qi][0] <= i:
                heapq.heappush(heap, -queries[qi][1])
                qi += 1
            while heap and -heap[0] < i:
                heapq.heappop(heap)
            while cover < nums[i]:
                # Drop queries that ended before i: they do not cover
                # this position and must never be spent on it.
                while heap and -heap[0] < i:
                    heapq.heappop(heap)
                if not heap:
                    return -1
                r = -heapq.heappop(heap)
                cover += 1
                diff[r + 1] -= 1
                used += 1
        return len(queries) - used
