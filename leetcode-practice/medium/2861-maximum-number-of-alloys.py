# LeetCode 2861. Maximum Number of Alloys — Medium
# https://leetcode.com/problems/maximum-number-of-alloys/
# Submission 2205452747 — Accepted, Python3
#
# My thinking: for one alloy composition, making m alloys
# needs comp[j] * m of each metal j, minus what is already in
# stock; the shortfall is bought at cost[j], and the total
# spend must stay within budget. That feasibility only gets
# harder as m grows, so I binary-search the most alloys each
# composition can make and keep the best over all compositions.
from typing import List


class Solution:
    def maxNumberOfAlloys(self, n: int, k: int, budget: int, composition: List[List[int]], stock: List[int], cost: List[int]) -> int:
        def can(comp, m):
            total = 0
            for j in range(n):
                need = comp[j] * m - stock[j]
                if need > 0:
                    total += need * cost[j]
                    if total > budget:
                        return False
            return True
        ans = 0
        for comp in composition:
            lo, hi = 0, 10 ** 9
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if can(comp, mid):
                    lo = mid
                else:
                    hi = mid - 1
            ans = max(ans, lo)
        return ans
