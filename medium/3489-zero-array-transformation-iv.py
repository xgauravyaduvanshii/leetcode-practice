# LeetCode 3489. Zero Array Transformation IV — Medium
# https://leetcode.com/problems/zero-array-transformation-iv/
# Submission 2207466990 — Accepted, Python3
#
# My thinking: the answer is the smallest k whose first k queries can
# zero the array, so binary search k and test each candidate. For one
# index, the queries covering it each contribute their val at most
# once for that index — and using a query for one index never blocks
# using it for another, because each query lets me pick any subset of
# its range. So each index is an independent subset-sum question: can
# some of its covering vals add up to exactly nums[i]? With vals at
# most 10 and nums[i] at most 1000, a bitset does this fast: bit b set
# means sum b is reachable, and each val v shifts the bitset left by v
# and ORs it in. If even all the queries cannot zero every index, the
# answer is -1; if nums is already all zero, k = 0 works.
from typing import List


class Solution:
    def minZeroArray(self, nums: List[int], queries: List[List[int]]) -> int:
        n = len(nums)
        # covering[i] = [(query index, val), ...] for every query whose
        # range includes i, in query order.
        covering = [[] for _ in range(n)]
        for j, (l, r, v) in enumerate(queries):
            for i in range(l, r + 1):
                covering[i].append((j, v))

        def feasible(k: int) -> bool:
            for i, target in enumerate(nums):
                if target == 0:
                    continue
                # bits: bit b set <=> some subset of the covering vals
                # seen so far sums to b. Start with only sum 0.
                bits = 1
                for j, v in covering[i]:
                    if j >= k:
                        break
                    bits |= bits << v
                # Only sums up to target matter; mask the rest away.
                bits &= (1 << (target + 1)) - 1
                if not (bits >> target) & 1:
                    return False
            return True

        if not feasible(len(queries)):
            return -1
        lo, hi = 0, len(queries)
        while lo < hi:
            mid = (lo + hi) // 2
            if feasible(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
