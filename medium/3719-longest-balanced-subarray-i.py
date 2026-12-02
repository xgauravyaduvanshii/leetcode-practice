# LeetCode 3719. Longest Balanced Subarray I — Medium
# https://leetcode.com/problems/longest-balanced-subarray-i/
# Submission 2208195174 — Accepted, Python3 (1001/1001)
#
# My thinking: a subarray is balanced when the number of
# distinct even values in it equals the number of distinct
# odd values. For each fixed left end I expand the right
# end one step at a time, keeping the set of distinct even
# values and the set of distinct odd values seen so far in
# the window. Whenever the two sets have the same size the
# window is balanced, so I update the longest length. With
# n <= 1500 the O(n^2) scan is fast enough, using O(n)
# extra space for the two sets.
class Solution:
    def longestBalanced(self, nums: List[int]) -> int:
        n = len(nums)
        best = 0
        for left in range(n):
            evens = set()
            odds = set()
            for right in range(left, n):
                if nums[right] % 2 == 0:
                    evens.add(nums[right])
                else:
                    odds.add(nums[right])
                length = right - left + 1
                if len(evens) == len(odds) and length > best:
                    best = length
        return best
