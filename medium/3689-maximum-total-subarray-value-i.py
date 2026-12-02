# LeetCode 3689. Maximum Total Subarray Value I — Medium
# https://leetcode.com/problems/maximum-total-subarray-value-i/
# Submission 2208116183 — Accepted, Python3 (937/937)
#
# My thinking: the value of a subarray is its maximum minus
# its minimum, and no subarray can beat the whole array on
# that score — the whole array contains the global maximum
# and the global minimum, so its value is max(nums) minus
# min(nums), the largest value any subarray can have. Since
# subarrays may overlap and the same one may be chosen more
# than once, I simply choose the whole array k times, for a
# total of k * (max(nums) - min(nums)). O(n) time, O(1)
# extra space.
class Solution:
    def maxTotalValue(self, nums: List[int], k: int) -> int:
        return k * (max(nums) - min(nums))
