# LeetCode 3493. Properties Graph — Medium
# https://leetcode.com/problems/properties-graph/
# Submission 2207468917 — Accepted, Python3
#
# My thinking: two rows are joined when they share at least k distinct
# values, so turn each row into a set (duplicates inside a row must not
# count twice — example 3 has [1, 1] vs [1, 1] sharing only 1 distinct
# value, below k = 2) and compare every pair of rows. A union-find
# merges each joined pair, and the number of distinct roots at the end
# is the number of connected components. n is at most 100, so the
# O(n^2 * m) pair checks are cheap.
from typing import List


class Solution:
    def numberOfComponents(self, properties: List[List[int]], k: int) -> int:
        n = len(properties)
        sets = [set(row) for row in properties]
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for i in range(n):
            for j in range(i + 1, n):
                if len(sets[i] & sets[j]) >= k:
                    ri, rj = find(i), find(j)
                    if ri != rj:
                        parent[ri] = rj
        return len({find(i) for i in range(n)})
