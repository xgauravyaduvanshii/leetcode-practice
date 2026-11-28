# LeetCode 2780. Minimum Index of a Valid Split — Medium
# https://leetcode.com/problems/minimum-index-of-a-valid-split/
# Submission 2205274981 — Accepted, Python3
#
# My thinking: the array has exactly one dominant element,
# found with Boyer-Moore voting. Count its total occurrences,
# then scan split points from the left: a split at i is valid
# when the dominant element is still dominant in both sides
# (more than half of each side). The first such i is the
# answer, or -1 when none exists.
class Solution:
    def minimumIndex(self, nums: list[int]) -> int:
        cand = count = 0
        for v in nums:
            if count == 0:
                cand, count = v, 1
            elif v == cand:
                count += 1
            else:
                count -= 1
        total = nums.count(cand)
        n = len(nums)
        left = 0
        for i, v in enumerate(nums):
            if v == cand:
                left += 1
            if i < n - 1 and left * 2 > i + 1 and (total - left) * 2 > n - i - 1:
                return i
        return -1
