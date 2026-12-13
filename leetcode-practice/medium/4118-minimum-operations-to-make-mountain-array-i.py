# LeetCode 4118. Minimum Operations to Make Mountain Array I — Medium
# https://leetcode.com/problems/minimum-operations-to-make-mountain-array-i/
# Submission 2209514586 — Accepted, Python3
#
# My thinking: for each position i and each possible value v,
# left[i][v] is the cheapest cost to make the prefix up to i strictly
# increasing and ending at v, and right[i][v] is the cheapest cost to
# make the suffix from i strictly decreasing starting at v; both use
# a prefix minimum over smaller values. A peak at i with value v then
# costs left[i][v] + right[i][v] - |nums[i] - v| (the peak's own cost
# counted twice), and I take the minimum over interior peaks and
# values. Values up to max(nums) + n always leave room for a peak,
# and n < 3 is impossible.
from itertools import accumulate


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        n = len(nums)
        if n < 3:
            return -1
        M = max(nums)
        V = M + n
        INF = 10 ** 12
        left = []
        prev = [INF] * (V + 1)
        for i, val in enumerate(nums):
            if i == 0:
                cur = [INF] + [abs(val - v) for v in range(1, V + 1)]
            else:
                pref = list(accumulate(prev, min))
                cur = [INF] + [pref[v - 1] + abs(val - v) if pref[v - 1] < INF else INF for v in range(1, V + 1)]
            left.append(cur)
            prev = cur
        ans = INF
        nxt = [INF] * (V + 1)
        for i in range(n - 1, -1, -1):
            val = nums[i]
            if i == n - 1:
                cur = [INF] + [abs(val - v) for v in range(1, V + 1)]
            else:
                pref = list(accumulate(nxt, min))
                cur = [INF] + [pref[v - 1] + abs(val - v) if pref[v - 1] < INF else INF for v in range(1, V + 1)]
            if 0 < i < n - 1:
                li = left[i]
                best = min(li[v] + cur[v] - abs(val - v) for v in range(1, V + 1) if li[v] < INF and cur[v] < INF)
                if best < ans:
                    ans = best
            nxt = cur
        return -1 if ans >= INF else ans
