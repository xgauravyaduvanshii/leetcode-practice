# LeetCode 3819. Rotate Non Negative Elements — Medium
# https://leetcode.com/problems/rotate-non-negative-elements/
# Submission 2208578570 — Accepted, Python3 (1023/1023)
#
# My thinking: only the non-negative elements move, and the negative
# ones stay exactly where they are. I collect the non-negative values
# in order, rotate that list left by k (mod its length, since rotating
# by the full length changes nothing), then write the rotated values
# back into the same non-negative positions. The negatives are never
# touched, so they end up exactly where they started.
class Solution:
    def rotateElements(self, nums: List[int], k: int) -> List[int]:
        idx = [i for i, x in enumerate(nums) if x >= 0]
        vals = [nums[i] for i in idx]
        m = len(vals)
        if m:
            k %= m
            vals = vals[k:] + vals[:k]
            for i, v in zip(idx, vals):
                nums[i] = v
        return nums
