# LeetCode 3224. Minimum Array Changes to Make Differences Equal — Medium
# https://leetcode.com/problems/minimum-array-changes-to-make-differences-equal/
# Submission 2206820495 — Accepted, Python3
#
# My thinking: pair up mirrored elements (a, b) with lo <= hi and
# current difference d = hi - lo. For a target difference x the
# pair costs 0 changes if x == d, 1 change if x is reachable by
# changing one side (x <= max(hi, k - lo)), else 2 changes. Sweep
# x from 0 to k with a difference array: each pair adds 1 change
# over [0, t] (t = max(hi, k - lo)) and is free exactly at d, so
# the running total minus the exact-d count gives the cost for
# each x; take the minimum.

from typing import List


class Solution:
    def minChanges(self, nums: List[int], k: int) -> int:
        n = len(nums)
        m = n // 2
        cnt0 = [0] * (k + 1)
        diff = [0] * (k + 2)
        for i in range(m):
            a = nums[i]
            b = nums[n - 1 - i]
            lo = a if a < b else b
            hi = b if a < b else a
            d = hi - lo
            cnt0[d] += 1
            t = hi if hi > k - lo else k - lo
            diff[0] += 1
            if t + 1 <= k:
                diff[t + 1] -= 1
        ans = 2 * m
        cur = 0
        for x in range(k + 1):
            cur += diff[x]
            cost = 2 * m - cur - cnt0[x]
            if cost < ans:
                ans = cost
        return ans
