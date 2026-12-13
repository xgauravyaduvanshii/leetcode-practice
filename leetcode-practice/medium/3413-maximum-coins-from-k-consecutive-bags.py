# LeetCode 3413. Maximum Coins From K Consecutive Bags — Medium
# https://leetcode.com/problems/maximum-coins-from-k-consecutive-bags/
# Submission 2207322859 — Accepted, Python3

# My thinking:
# The segments never overlap, so after sorting them by their left end I
# can prefix-sum each segment's total coins. Any window of k consecutive
# bags can be slid left or right until one of its ends touches a segment
# boundary without losing coins (bags sliding out on one side are empty
# gaps, bags sliding in on the other side only add coins), so the best
# window is always anchored either at some segment's left end or at
# some segment's right end. For each anchor I binary-search the far
# segment the window reaches, take the prefix-sum difference, and trim
# the part of that far segment that sticks out past the window's edge.

from bisect import bisect_left, bisect_right
from typing import List


class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        coins.sort()
        n = len(coins)
        pref = [0] * (n + 1)
        for i, (l, r, c) in enumerate(coins):
            pref[i + 1] = pref[i] + (r - l + 1) * c
        starts = [c[0] for c in coins]
        ends = [c[1] for c in coins]
        ans = 0
        for i in range(n):
            # Window of k bags starting at coins[i][0].
            end = coins[i][0] + k - 1
            j = bisect_right(starts, end) - 1
            total = pref[j + 1] - pref[i]
            if coins[j][1] > end:
                total -= (coins[j][1] - end) * coins[j][2]
            ans = max(ans, total)
            # Window of k bags ending at coins[i][1].
            start = coins[i][1] - k + 1
            j = bisect_left(ends, start)
            total = pref[i + 1] - pref[j]
            if coins[j][0] < start:
                total -= (start - coins[j][0]) * coins[j][2]
            ans = max(ans, total)
        return ans
