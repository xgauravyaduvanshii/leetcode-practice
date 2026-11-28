# LeetCode 2779. Maximum Beauty of an Array After Applying Operation — Medium
# https://leetcode.com/problems/maximum-beauty-of-an-array-after-applying-operation/
# Submission 2205272739 — Accepted, Python3
#
# My thinking: after sorting, any group of numbers that can
# all be made equal must fit in a window of size 2k (each can
# move at most k, so the target value is within k of both
# ends). Slide a window over the sorted array keeping
# nums[right] - nums[left] <= 2k; the widest window is the
# longest equal subsequence achievable.
class Solution:
    def maximumBeauty(self, nums: list[int], k: int) -> int:
        nums.sort()
        ans = 0
        left = 0
        for right, v in enumerate(nums):
            while v - nums[left] > 2 * k:
                left += 1
            ans = max(ans, right - left + 1)
        return ans
