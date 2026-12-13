# LeetCode 4127. Maximum Billboard Revenue — Medium
# https://leetcode.com/problems/maximum-billboard-revenue/
# Submission 2209533232 — Accepted, Python3
#
# My thinking: with positions sorted, pref[i] is the best revenue
# using cities up to i with the gap rule, and suff[i] the best from i
# onward — both are weighted interval scheduling by binary search. A
# digital billboard at i earns boost * revenue[i] but needs 2*gap
# clearance, so I add the best revenue from cities at most
# positions[i] - 2*gap and from cities at least positions[i] + 2*gap.
# The answer is the best of no digital billboard and each digital
# choice.
import bisect


class Solution:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
        n = len(positions)
        pref = [0] * n
        for i in range(n):
            j = bisect.bisect_right(positions, positions[i] - gap, 0, i) - 1
            take = revenue[i] + (pref[j] if j >= 0 else 0)
            pref[i] = take if i == 0 else max(pref[i - 1], take)
        suff = [0] * n
        for i in range(n - 1, -1, -1):
            j = bisect.bisect_left(positions, positions[i] + gap, i + 1)
            take = revenue[i] + (suff[j] if j < n else 0)
            suff[i] = take if i == n - 1 else max(suff[i + 1], take)
        ans = pref[-1]
        for i in range(n):
            left = bisect.bisect_right(positions, positions[i] - 2 * gap, 0, i) - 1
            right = bisect.bisect_left(positions, positions[i] + 2 * gap, i + 1)
            cand = boost * revenue[i] + (pref[left] if left >= 0 else 0) + (suff[right] if right < n else 0)
            ans = max(ans, cand)
        return ans
