# LeetCode 2799. Count Complete Subarrays in an Array — Medium
# https://leetcode.com/problems/count-complete-subarrays-in-an-array/
# Submission 2205294814 — Accepted, Python3
#
# My thinking: a subarray is complete when it holds all k
# distinct values of the whole array. Slide a window: expand
# the right end until the window is complete, then every
# extension of the right end stays complete, so add n - right
# subarrays starting at left, and move left forward.
class Solution:
    def countCompleteSubarrays(self, nums: list[int]) -> int:
        k = len(set(nums))
        n = len(nums)
        cnt = {}
        ans = 0
        left = 0
        for right, v in enumerate(nums):
            cnt[v] = cnt.get(v, 0) + 1
            while len(cnt) == k:
                ans += n - right
                cnt[nums[left]] -= 1
                if cnt[nums[left]] == 0:
                    del cnt[nums[left]]
                left += 1
        return ans
