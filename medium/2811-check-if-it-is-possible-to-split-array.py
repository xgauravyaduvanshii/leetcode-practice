# LeetCode 2811. Check if it is Possible to Split Array — Medium
# https://leetcode.com/problems/check-if-it-is-possible-to-split-array/
# Submission 2205309256 — Accepted, Python3
#
# My thinking: an array of length 1 or 2 always splits (its
# pieces are single elements). For longer arrays, some split
# must cut next to an adjacent pair whose sum reaches m —
# that pair can be peeled off as a good piece, and the rest
# follows by the same argument. So the whole array splits
# exactly when some adjacent pair sums to at least m.
class Solution:
    def canSplitArray(self, nums: list[int], m: int) -> bool:
        if len(nums) <= 2:
            return True
        return any(a + b >= m for a, b in zip(nums, nums[1:]))
