# LeetCode 3872. Longest Arithmetic Sequence After Changing At Most One Element — Medium
# https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
# Submission 2208843778 — Accepted, Python3 (911/911)
#
# My thinking: I precompute, in O(n), how long the arithmetic run ending
# at each index is (left) and how long the run starting at each index is
# (right). Changing one element can extend a run by one at either end,
# so the best run plus one is a starting answer. For each position i I
# also try replacing nums[i] to join the run on its left with the run on
# its right: the new middle value forces the common difference to be
# (nums[i+1] - nums[i-1]) / 2, which must be a whole number, and each
# side only counts if its own run already has that difference — otherwise
# that side contributes just its single neighbour (a truncated join).
# Extending only the left run or only the right run is covered by the
# same per-position checks.
from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: length of the arithmetic run ending at i.
        left = [1] * n
        left[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        # right[i]: length of the arithmetic run starting at i.
        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        # Best run unchanged, or extended by one element at either end.
        answer = min(n, max(left) + 1)

        for i in range(1, n - 1):
            # Replace nums[i] to continue the left run, or the right run.
            answer = max(answer, left[i - 1] + 1)
            answer = max(answer, right[i + 1] + 1)

            # Replace nums[i] to join both sides through it.
            gap = nums[i + 1] - nums[i - 1]
            if gap % 2 == 0:
                diff = gap // 2
                left_len = left[i - 1]
                if left_len >= 2 and nums[i - 1] - nums[i - 2] != diff:
                    left_len = 1
                right_len = right[i + 1]
                if right_len >= 2 and nums[i + 2] - nums[i + 1] != diff:
                    right_len = 1
                answer = max(answer, left_len + 1 + right_len)

        return min(answer, n)
