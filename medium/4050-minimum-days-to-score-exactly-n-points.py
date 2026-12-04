# LeetCode 4050. Minimum Days to Score Exactly N Points — Medium
# https://leetcode.com/problems/minimum-days-to-score-exactly-n-points/
# Submission 2209340923 — Accepted, Python3
#
# My thinking: each earning streak of length L scores the triangular
# number L * (L + 1) / 2 and costs L + 1 days (the L earning days plus
# the skip that resets the streak before it). I build, day by day, a
# bitset of the scores reachable in exactly that many days: from any
# score reachable d - L - 1 days ago I can add a streak of length L
# and reach a new score on day d. The first day whose bitset contains
# n is the minimum number of days.
class Solution:
    def minDays(self, n: int) -> int:
        mask = (1 << (n + 1)) - 1
        dps = [1]
        d = 0
        while True:
            d += 1
            cur = dps[-1]
            L = 1
            while L <= d:
                t = L * (L + 1) // 2
                if t > n:
                    break
                prev = 1 if d - L - 1 < 0 else dps[d - L - 1]
                cur |= (prev << t) & mask
                L += 1
            dps.append(cur)
            if (cur >> n) & 1:
                return d
