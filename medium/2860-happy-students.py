# LeetCode 2860. Happy Students — Medium
# https://leetcode.com/problems/happy-students/
# Submission 2205452081 — Accepted, Python3
#
# My thinking: sort the numbers, then try every possible group
# size k from 0 to n. Taking the k smallest as the selected
# group is best — if any selection of k students can be happy,
# the k smallest can too. The group is happy exactly when every
# selected student has nums < k and every unselected student
# has nums > k, and after sorting those are just the two border
# checks: nums[k - 1] < k and nums[k] > k.
from typing import List


class Solution:
    def countWays(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        ans = 0
        for k in range(n + 1):
            if k > 0 and nums[k - 1] >= k:
                continue
            if k < n and nums[k] <= k:
                continue
            ans += 1
        return ans
