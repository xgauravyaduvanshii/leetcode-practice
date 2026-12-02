# LeetCode 3634. Minimum Removals to Balance Array — Medium
# https://leetcode.com/problems/minimum-removals-to-balance-array/
# Submission 2207998230 — Accepted, Python3 (985/985)
#
# My thinking: after sorting, any balanced remainder must be a
# contiguous slice of the sorted array — removing elements from
# the ends is the only way to shrink the max/min spread. So the
# task becomes finding the longest window whose max is at most
# k times its min, and the answer is n minus that length. A
# two-pointer window does it in one pass: the right end only
# moves forward, and the left end moves forward just enough to
# restore nums[right] <= k * nums[left]. Every window seen is
# balanced, and the longest one is the best keep. O(n log n)
# time for the sort, O(1) extra space.
class Solution:
    def minRemoval(self, nums: List[int], k: int) -> int:
        nums.sort()
        n = len(nums)
        best = 1
        left = 0
        for right in range(n):
            while nums[right] > k * nums[left]:
                left += 1
            best = max(best, right - left + 1)
        return n - best
