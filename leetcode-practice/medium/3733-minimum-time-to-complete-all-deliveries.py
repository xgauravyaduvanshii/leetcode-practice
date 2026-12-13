# LeetCode 3733. Minimum Time to Complete All Deliveries — Medium
# https://leetcode.com/problems/minimum-time-to-complete-all-deliveries/
# Submission 2208212827 — Accepted, Python3 (1026/1026)
#
# My thinking: the answer is monotone in T — if T hours
# suffice, so does any larger T — so I binary-search the
# smallest T in [0, 4 * 10^9]. For a given T, drone i has
# c_i = T - T // r_i usable hours (every hour except the
# multiples of r_i). The hours both drones can use are the
# shared hours: T - T // r1 - T // r2 + T // lcm, where lcm
# comes from gcd(r1, r2). Drone 1's exclusive hours are the
# multiples of r2 that are not multiples of r1, T // r2 -
# T // lcm, and symmetrically for drone 2. T is feasible
# when d1 <= c1 and d2 <= c2 and the deliveries that cannot
# fit in the exclusive hours, max(0, d1 - exclusive1) +
# max(0, d2 - exclusive2), fit in the shared hours.
# O(log 4 * 10^9) time, O(1) extra space.
from math import gcd


class Solution:
    def minimumTime(self, d: List[int], r: List[int]) -> int:
        d1, d2 = d
        r1, r2 = r
        lcm = r1 // gcd(r1, r2) * r2

        def feasible(t: int) -> bool:
            c1 = t - t // r1
            c2 = t - t // r2
            if d1 > c1 or d2 > c2:
                return False
            shared = t - t // r1 - t // r2 + t // lcm
            exclusive1 = t // r2 - t // lcm
            exclusive2 = t // r1 - t // lcm
            return (
                max(0, d1 - exclusive1) + max(0, d2 - exclusive2) <= shared
            )

        lo, hi = 0, 4000000000
        while lo < hi:
            mid = (lo + hi) // 2
            if feasible(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
