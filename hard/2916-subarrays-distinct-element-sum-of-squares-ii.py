# LeetCode 2916. Subarrays Distinct Element Sum of Squares II — Hard
# https://leetcode.com/problems/subarrays-distinct-element-sum-of-squares-ii/
# Submission 2211269717 — Accepted, Python3
#
# My thinking: I sweep the right edge and keep, in a
# Fenwick tree, the distinct count of every subarray
# ending here. Extending by one value raises the count
# by one for all starts after its previous occurrence,
# so the sum of squares grows by twice the old counts
# plus one per start.

from typing import List


class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        MOD = 10 ** 9 + 7
        n = len(nums)
        N = n + 2
        bit1 = [0] * (N + 2)
        bit2 = [0] * (N + 2)
        def bit_add(bit, idx, delta):
            while idx <= N:
                bit[idx] = (bit[idx] + delta) % MOD
                idx += idx & -idx
        def bit_sum(bit, idx):
            s = 0
            while idx > 0:
                s += bit[idx]
                idx -= idx & -idx
            return s % MOD
        def range_add(l, r, v):
            l1 = l + 1
            r1 = r + 1
            bit_add(bit1, l1, v)
            bit_add(bit1, r1 + 1, -v)
            bit_add(bit2, l1, v * (l1 - 1))
            bit_add(bit2, r1 + 1, -v * r1)
        def prefix_sum(p):
            if p < 0:
                return 0
            p1 = p + 1
            return (bit_sum(bit1, p1) * p1 - bit_sum(bit2, p1)) % MOD
        def range_sum(l, r):
            if l > r:
                return 0
            return (prefix_sum(r) - prefix_sum(l - 1)) % MOD
        last = {}
        f = 0
        ans = 0
        for i, x in enumerate(nums):
            prev = last.get(x, -1)
            L = prev + 1
            if L < i:
                s = range_sum(L, i - 1)
                f = (f + 2 * s + (i - L) + 1) % MOD
            else:
                f = (f + 1) % MOD
            ans = (ans + f) % MOD
            range_add(L, i, 1)
            last[x] = i
        return ans
