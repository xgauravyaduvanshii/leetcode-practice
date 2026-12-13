# LeetCode 3532. Path Existence Queries in a Graph I — Medium
# https://leetcode.com/problems/path-existence-queries-in-a-graph-i/
# Submission 2207686931 — Accepted, Python3 (551/551)
#
# My thinking: nums is sorted, so an edge only ever joins values
# that are close, and any path between two nodes has to step through
# neighbours in sorted order. That means i and i + 1 are joined
# exactly when nums[i + 1] - nums[i] <= maxDiff, and the whole graph
# falls into contiguous blocks split wherever that gap is too big.
# Two nodes connect exactly when they land in the same block, so I
# walk once down the array handing out a block id that bumps up at
# each wide gap, then each query is just comparing two block ids.
from typing import List


class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[bool]:
        comp = [0] * n
        for i in range(1, n):
            comp[i] = comp[i - 1] + (1 if nums[i] - nums[i - 1] > maxDiff else 0)
        return [comp[u] == comp[v] for u, v in queries]
