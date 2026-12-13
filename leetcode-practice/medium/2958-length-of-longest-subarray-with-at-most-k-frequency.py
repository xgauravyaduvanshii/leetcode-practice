# LeetCode 2958. Length of Longest Subarray With at Most K Frequency — Medium
# https://leetcode.com/problems/length-of-longest-subarray-with-at-most-k-frequency/
# Submission 2206133982 — Accepted, Python3
#
# My thinking: a sliding window with a frequency table. I extend
# the right end one step at a time, and whenever the new value has
# appeared more than k times I move the left end forward until it
# is back within k. Every window I look at is valid, so the longest
# one seen is the answer.
class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        freq = {}
        left = 0
        best = 0
        for right, x in enumerate(nums):
            freq[x] = freq.get(x, 0) + 1
            while freq[x] > k:
                freq[nums[left]] -= 1
                left += 1
            best = max(best, right - left + 1)
        return best
