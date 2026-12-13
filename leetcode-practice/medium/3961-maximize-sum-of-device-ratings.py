# LeetCode 3961. Maximize Sum of Device Ratings — Medium
# https://leetcode.com/problems/maximize-sum-of-device-ratings/
# Submission 2208988907 — Accepted, Python3 (504/504 testcases)
#
# My thinking: for each device I note its smallest unit mn1 and its
# second smallest mn2. With no transfers the answer is the sum of
# the mn1s. Using a device as a source gains mn2 - mn1 (a
# single-unit device gets a gain of -1, so it is never a gainful
# source), and its smallest unit is sent to one destination device
# — sending everything to a single destination is best, because
# only that device's rating is capped by the received units.
# Grouping the gains by mn1 value, H(t) = t + (gains of devices
# whose mn1 is at least t) is the best total when the destination
# ends up rated t, and a prefix maximum over t lets me try every
# device as the destination, correcting for the destination's own
# gain when it is itself a source.
from typing import List


class Solution:
    def maxRatings(self, units: List[List[int]]) -> int:
        a = []
        g = []
        total = 0
        for row in units:
            mn1 = 10 ** 9
            mn2 = 10 ** 9
            for x in row:
                if x < mn1:
                    mn2 = mn1
                    mn1 = x
                elif x < mn2:
                    mn2 = x
            a.append(mn1)
            total += mn1
            if len(row) >= 2:
                g.append(mn2 - mn1)
            else:
                g.append(-1)
        from collections import defaultdict
        gain_by_a = defaultdict(int)
        for ai, gi in zip(a, g):
            if gi > 0:
                gain_by_a[ai] += gi
        distinct = sorted(set(a))
        suffix = 0
        pref = {}
        best = -10 ** 30
        # H(t) for t in descending order, then prefix max ascending
        h = {}
        for t in reversed(distinct):
            suffix += gain_by_a.get(t, 0)
            h[t] = t + suffix
        for t in distinct:
            if h[t] > best:
                best = h[t]
            pref[t] = best
        ans = total
        for ai, gi in zip(a, g):
            cand = total - ai - (gi if gi > 0 else 0) + pref[ai]
            if cand > ans:
                ans = cand
        return ans
