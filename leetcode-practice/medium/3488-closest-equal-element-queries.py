# LeetCode 3488. Closest Equal Element Queries — Medium
# https://leetcode.com/problems/closest-equal-element-queries/
# Submission 2207463012 — Accepted, Python3

# My thinking: the answer for an index depends only on the other
# indices holding the same value, and the array is circular, so I
# group indices by value first. Inside one group the indices are
# already in increasing order, and on a circle each index's nearest
# equal neighbour is simply the previous or the next index in that
# group, wrapping around at the ends — distances taken modulo n so
# the wrap-around steps count correctly. A group of one has no
# neighbour, so its answer is -1. Each query is then a lookup.

from collections import defaultdict
from typing import List


class Solution:
    def solveQueries(self, nums: List[int], queries: List[int]) -> List[int]:
        n = len(nums)
        pos = defaultdict(list)
        for i, v in enumerate(nums):
            pos[v].append(i)
        best = {}
        for idxs in pos.values():
            if len(idxs) == 1:
                best[idxs[0]] = -1
                continue
            m = len(idxs)
            for t, idx in enumerate(idxs):
                prev_idx = idxs[t - 1]  # wraps to the last index for t == 0
                next_idx = idxs[(t + 1) % m]
                d = min((idx - prev_idx) % n, (next_idx - idx) % n)
                best[idx] = d
        return [best[q] for q in queries]
