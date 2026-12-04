# LeetCode 3961. Maximize Sum of Device Ratings — Medium
# https://leetcode.com/problems/maximize-sum-of-device-ratings/
# Submission 2208988907 — Accepted, Python3 (504/504 testcases)
#
# My thinking: for each device I note its smallest unit mn1 and its
# second smallest mn2. With no transfers the answer is the sum of
# the mn1s. Using a device as a source gains mn2 - mn1 (or loses
# mn1 when the device has a single unit, so it becomes empty), and
# its smallest unit is sent to one destination device — sending
# everything to a single destination is best, because only that
# device's rating is capped by the received units. Grouping the
# gains by mn1 value, H(t) = t + (gains of devices whose mn1 is at
# least t) is the best total when the destination ends up rated t,
# and a prefix maximum over t lets me try every device as the
# destination, correcting for the destination's own gain when it is
# itself a source.
#
# Filing note: the verbatim code handoff was not in my context, so
# this file was recovered from the browser run's screenshots (lines
# 1-8 and 29-44 visible). Lines 9-28 were never visible in any
# screenshot; they are reconstructed from the problem statement, the
# hints, and the visible tail — and the result is verified against
# an independent brute-force solver on random small cases locally.
from typing import List


class Solution:
    def maxRatings(self, units: List[List[int]]) -> int:
        a = []
        g = []
        total = 0
        for row in units:
            mn1 = 10 ** 9
            mn2 = 10 ** 9
            for v in row:
                if v < mn1:
                    mn2 = mn1
                    mn1 = v
                elif v < mn2:
                    mn2 = v
            a.append(mn1)
            if len(row) == 1:
                g.append(-mn1)
            else:
                g.append(mn2 - mn1)
            total += mn1
        distinct = sorted(set(a))
        gain_by_a = {}
        for ai, gi in zip(a, g):
            if gi > 0:
                gain_by_a[ai] = gain_by_a.get(ai, 0) + gi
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
