# LeetCode 4107. Count Valid Suffix Sorts I — Medium
# https://leetcode.com/problems/count-valid-suffix-sorts-i/
# Submission 2209498031 — Accepted, Python3
#
# My thinking: sorting a suffix in non-increasing order can only
# produce target if the two arrays have the same multiset. Let p be
# the length of the common prefix (the prefix must stay untouched)
# and q the start of the longest non-increasing suffix of target
# (the sorted suffix must already be non-increasing). A start i
# works exactly when q <= i <= min(p, n-1), so the count is
# hi - q + 1, or 0 when q > hi.
class Solution:
    def countSuffix(self, nums: list[int], target: list[int]) -> int:
        if sorted(nums) != sorted(target):
            return 0
        n = len(nums)
        p = 0
        while p < n and nums[p] == target[p]:
            p += 1
        q = n - 1
        while q > 0 and target[q - 1] >= target[q]:
            q -= 1
        hi = min(p, n - 1)
        if q > hi:
            return 0
        return hi - q + 1
