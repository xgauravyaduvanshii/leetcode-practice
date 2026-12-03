# LeetCode 3919. Minimum Cost to Move Between Indices — Medium
# https://leetcode.com/problems/minimum-cost-to-move-between-indices/
# Submission 2208900243 — Accepted, Python3 (1009/1009 testcases)
#
# My thinking: a direct jump from x to y costs the value gap between
# them, which is exactly the sum of the gaps it crosses — so walking
# through the indices in between is never worse than jumping, and
# the only saving comes from a cost-1 move to an index's closest
# neighbour. Crossing one gap therefore has a fixed price in each
# direction: going right it costs 1 when the left index's closest
# neighbour is the right one, otherwise the gap itself; going left
# it costs 1 when the right index's closest neighbour is the left
# one, otherwise the gap itself. I build one prefix sum of the
# rightward gap prices and one of the leftward gap prices, and each
# query is the difference of two prefix sums in the direction of
# travel, which is O(1) after an O(n) setup.
class Solution:
    def minCost(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)
        closest = [0] * n
        closest[0] = 1
        closest[n - 1] = n - 2
        for i in range(1, n - 1):
            left = nums[i] - nums[i - 1]
            right = nums[i + 1] - nums[i]
            closest[i] = i - 1 if left <= right else i + 1
        right_pref = [0] * n
        for i in range(n - 1):
            cost = 1 if closest[i] == i + 1 else nums[i + 1] - nums[i]
            right_pref[i + 1] = right_pref[i] + cost
        left_pref = [0] * n
        for i in range(1, n):
            cost = 1 if closest[i] == i - 1 else nums[i] - nums[i - 1]
            left_pref[i] = left_pref[i - 1] + cost
        ans = []
        for l, r in queries:
            if l < r:
                ans.append(right_pref[r] - right_pref[l])
            elif l > r:
                ans.append(left_pref[l] - left_pref[r])
            else:
                ans.append(0)
        return ans
