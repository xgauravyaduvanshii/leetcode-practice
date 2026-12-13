# LeetCode 3282. Reach End of Array With Max Score — Medium
# https://leetcode.com/problems/reach-end-of-array-with-max-score/
# Submission 2206975630 — Accepted, Python3

# My thinking:
# A jump's score is its length times the value I jump from, so I want to
# stay on the biggest value I have seen for as long as possible. From
# where I stand I jump straight to the first index ahead with a strictly
# bigger value — nothing in between beats staying put — and if no bigger
# value exists I jump straight to the end. Each index is left once, so
# the whole walk is one linear scan.

from typing import List


class Solution:
    def findMaximumScore(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        i = 0
        while i < n - 1:
            j = i + 1
            while j < n and nums[j] <= nums[i]:
                j += 1
            if j == n:
                j = n - 1
            ans += (j - i) * nums[i]
            i = j
        return ans
