# LeetCode 3698. Split Array With Minimum Difference — Medium
# https://leetcode.com/problems/split-array-with-minimum-difference/
# Submission 2208180502 — Accepted, Python3 (1004/1004)
#
# My thinking: a split after index i is valid exactly when
# the left part is strictly increasing and the right part
# is strictly decreasing. The left part fails only at the
# first index j where nums[j] >= nums[j+1] — call it
# badInc (or n - 1 if there is none) — so a valid split
# needs i <= badInc. The right part fails only at the last
# index j where nums[j] <= nums[j+1] — call it badDec (or
# -1 if there is none) — so a valid split needs i >= badDec.
# Valid splits are therefore i in [max(0, badDec),
# min(n - 2, badInc)], and if that range is empty the answer
# is -1. With prefix sums, the difference for a split i is
# |pref[i+1] - (total - pref[i+1])|, and I take the minimum
# over the valid range. Sums can reach 10^10, so Python's
# unbounded ints (and 64-bit sums in the Java version) are
# what make this safe. O(n) time, O(n) extra space.
class Solution:
    def splitArray(self, nums: List[int]) -> int:
        n = len(nums)
        bad_inc = n - 1
        for j in range(n - 1):
            if nums[j] >= nums[j + 1]:
                bad_inc = j
                break
        bad_dec = -1
        for j in range(n - 2, -1, -1):
            if nums[j] <= nums[j + 1]:
                bad_dec = j
                break
        lo = max(0, bad_dec)
        hi = min(n - 2, bad_inc)
        if lo > hi:
            return -1
        pref = [0] * (n + 1)
        for i, value in enumerate(nums):
            pref[i + 1] = pref[i] + value
        total = pref[n]
        best = None
        for i in range(lo, hi + 1):
            diff = abs(pref[i + 1] - (total - pref[i + 1]))
            if best is None or diff < best:
                best = diff
        return best
