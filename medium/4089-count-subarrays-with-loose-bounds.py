# LeetCode 4089. Count Subarrays With Loose Bounds — Medium
# https://leetcode.com/problems/count-subarrays-with-loose-bounds/
# Submission 2209466081 — Accepted, Python3
#
# My thinking: a loose-bound subarray cannot cross an out-of-range
# element, so the array splits into maximal runs of in-range
# elements. A run of length L contains L*(L+1)/2 subarrays; I add
# that up over the runs.
class Solution:
    def countSubarrays(self, nums: list[int], minK: int, maxK: int) -> int:
        total = 0
        run = 0
        for x in nums:
            if minK <= x <= maxK:
                run += 1
            else:
                total += run * (run + 1) // 2
                run = 0
        total += run * (run + 1) // 2
        return total
