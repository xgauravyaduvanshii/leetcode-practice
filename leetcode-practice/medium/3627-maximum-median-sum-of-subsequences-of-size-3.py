# LeetCode 3627. Maximum Median Sum of Subsequences of Size 3 — Medium
# https://leetcode.com/problems/maximum-median-sum-of-subsequences-of-size-3/
# Submission 2207985477 — Accepted, Python3 (747/747)
#
# My thinking: sort the array and think greedily about what a
# median can be. In each triple the median is the middle value,
# so to make a median large I pair it with one larger element
# (which never becomes a median itself) and one smaller element
# (a cheap filler). With n = 3k there are k medians; the k
# largest elements are best spent as the "one larger" partners,
# which leaves the medians as the next k elements down: after
# sorting, the medians are exactly the elements at indices
# k, k+2, k+4, ..., k+2(k-1). Their sum is the maximum. O(n log n)
# time for the sort, O(1) extra space.
class Solution:
    def maximumMedianSum(self, nums: list[int]) -> int:
        nums.sort()
        k = len(nums) // 3
        return sum(nums[k + 2 * i] for i in range(k))
