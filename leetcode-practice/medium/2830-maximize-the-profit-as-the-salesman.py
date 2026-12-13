# LeetCode 2830. Maximize the Profit as the Salesman — Medium
# https://leetcode.com/problems/maximize-the-profit-as-the-salesman/
# Submission 2205337500 — Accepted, Python3
#
# My thinking: weighted interval scheduling. Sort the
# offers by end day; for each offer, either skip it or take
# it plus the best profit from offers ending before its
# start day (strictly before — the ranges are inclusive, so
# an offer ending on the start day shares a house). A binary
# search over the sorted end days finds that earlier profit.
import bisect


class Solution:
    def maximizeTheProfit(self, n: int, offers: list[list[int]]) -> int:
        offers.sort(key=lambda o: o[1])
        ends = [o[1] for o in offers]
        dp = [0] * (len(offers) + 1)
        for i, (s, e, g) in enumerate(offers):
            j = bisect.bisect_left(ends, s)
            dp[i + 1] = max(dp[i], dp[j] + g)
        return dp[-1]
