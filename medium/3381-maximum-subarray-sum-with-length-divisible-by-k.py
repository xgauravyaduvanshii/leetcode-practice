# LeetCode 3381. Maximum Subarray Sum With Length Divisible by K — Medium
# https://leetcode.com/problems/maximum-subarray-sum-with-length-divisible-by-k/
# Submission 2207273460 — Accepted, Python3 (660/660)

# My thinking:
# A subarray nums[l:r] has length divisible by k exactly when the
# prefix indices l and r leave the same remainder modulo k, and its
# sum is pref[r] - pref[l]. So for each remainder I only need the
# smallest prefix sum seen so far with that remainder: scanning the
# prefix sums once, the best subarray ending at r is pref[r] minus
# that minimum. Starting with pref[0] = 0 at remainder 0 makes the
# whole array (and any prefix) a candidate too.
from typing import List


class Solution:
    def maxSubarraySum(self, nums: List[int], k: int) -> int:
        INF = float("inf")
        min_pref = [INF] * k
        min_pref[0] = 0
        pref = 0
        best = -INF
        for i, x in enumerate(nums, 1):
            pref += x
            r = i % k
            if min_pref[r] != INF:
                best = max(best, pref - min_pref[r])
            min_pref[r] = min(min_pref[r], pref)
        return best
