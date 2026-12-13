# LeetCode 4121. Minimum Cost to Make All Array Elements Equal — Medium
# https://leetcode.com/problems/minimum-cost-to-make-all-array-elements-equal/
# Submission 2209518687 — Accepted, Python3
#
# My thinking: making everything equal to the value v of one maximal
# run costs (n - run length) * v: a prefix operation from the run's
# first index spreads v left and a suffix operation from its last
# index spreads v right, each element outside the run being
# overwritten once at cost v. A run that is a single element at index
# 0 or at index n - 1 cannot spread at all, since no operation may be
# centred there, so those runs are skipped. I take the cheapest usable
# run.
class Solution:
    def minCost(self, nums: list[int]) -> int:
        n = len(nums)
        ans = None
        i = 0
        while i < n:
            j = i
            while j + 1 < n and nums[j + 1] == nums[i]:
                j += 1
            if not (j == 0 or i == n - 1):
                cand = (n - (j - i + 1)) * nums[i]
                ans = cand if ans is None else min(ans, cand)
            i = j + 1
        return ans if ans is not None else 0
