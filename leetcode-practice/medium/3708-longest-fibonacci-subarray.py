# LeetCode 3708. Longest Fibonacci Subarray — Medium
# https://leetcode.com/problems/longest-fibonacci-subarray/
# Submission 2208189968 — Accepted, Python3 (882/882)
#
# My thinking: a subarray is Fibonacci exactly when every
# element from the third onward equals the sum of the two
# before it, and every subarray of length 1 or 2 is
# Fibonacci by definition. So I walk the array once,
# keeping the length of the Fibonacci run ending at the
# current index: it starts at 2, grows by one whenever
# nums[i] == nums[i - 1] + nums[i - 2], and resets to 2
# the moment that equality fails. The answer is the
# largest run length I ever see. O(n) time, O(1) extra
# space.
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        best = 2
        current = 2
        for i in range(2, len(nums)):
            if nums[i] == nums[i - 1] + nums[i - 2]:
                current += 1
            else:
                current = 2
            if current > best:
                best = current
        return best
