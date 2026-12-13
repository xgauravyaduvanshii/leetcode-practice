# LeetCode 3814. Maximum Capacity Within Budget — Medium
# https://leetcode.com/problems/maximum-capacity-within-budget/
# Submission 2208572321 — Accepted, Python3 (1023/1023)
#
# My thinking: at most two machines, and their total cost must stay
# strictly under the budget. I sort the machines by cost and keep a
# prefix array of the best capacity seen so far. For each machine taken
# as the second (more expensive) one, I binary-search the cheapest
# prefix of machines whose cost is small enough to pair with it, and
# combine its capacity with the best prefix capacity. A single machine
# on its own is also a candidate. Sorting plus the binary search makes
# the whole thing O(n log n).
class Solution:
    def maxCapacity(self, costs: List[int], capacity: List[int], budget: int) -> int:
        pairs = sorted(zip(costs, capacity))
        n = len(pairs)
        pref = [0] * n
        for i in range(n):
            pref[i] = pairs[i][1] if i == 0 else max(pref[i - 1], pairs[i][1])
        ans = 0
        for i in range(n):
            c, cap = pairs[i]
            if c < budget:
                ans = max(ans, cap)
            limit = budget - c
            lo, hi, j = 0, i - 1, -1
            while lo <= hi:
                mid = (lo + hi) // 2
                if pairs[mid][0] < limit:
                    j = mid
                    lo = mid + 1
                else:
                    hi = mid - 1
            if j >= 0:
                ans = max(ans, cap + pref[j])
        return ans
