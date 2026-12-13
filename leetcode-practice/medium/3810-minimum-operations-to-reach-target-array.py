# LeetCode 3810. Minimum Operations to Reach Target Array — Medium
# https://leetcode.com/problems/minimum-operations-to-reach-target-array/
# Submission 2208567874 — Accepted, Python3 (1014/1014)
#
# My thinking: one operation picks a value x and fixes every maximal
# run of x at once, so each distinct wrong value needs its own
# operation — but one operation handles all of that value's runs
# together. Positions already equal to the target need nothing. So the
# answer is simply how many distinct values appear at positions where
# nums and target differ.
class Solution:
    def minOperations(self, nums: List[int], target: List[int]) -> int:
        return len({x for x, t in zip(nums, target) if x != t})
