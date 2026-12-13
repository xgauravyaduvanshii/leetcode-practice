# LeetCode 3914. Minimum Operations to Make Array Non Decreasing — Medium
# https://leetcode.com/problems/minimum-operations-to-make-array-non-decreasing/
# Submission 2208895732 — Accepted, Python3 (999/999 testcases)
#
# My thinking: an operation raises a whole subarray, so to fix a
# drop between two neighbours I must raise everything from the
# lower element onward — raising just that suffix by the size of
# the drop. Raising a suffix never changes any later drop, because
# both sides of it rise together, and it can only shrink the drop
# before it, so each drop can be fixed on its own and the costs
# simply add up. The minimum total cost is therefore the sum of
# all positive drops nums[i-1] - nums[i], one linear pass, O(n)
# time and O(1) extra space.
class Solution:
    def minOperations(self, nums: list[int]) -> int:
        total = 0
        for i in range(1, len(nums)):
            if nums[i] < nums[i - 1]:
                total += nums[i - 1] - nums[i]
        return total
