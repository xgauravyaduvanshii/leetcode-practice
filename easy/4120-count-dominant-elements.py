# LeetCode 4120. Count Dominant Elements — Easy
# https://leetcode.com/problems/count-dominant-elements/
# Submission 2209668045 — Accepted, Python3 (938/938 testcases)
#
# My thinking: an element is dominant when it is at least the average
# of its immediate neighbours. I compare the value times the number
# of neighbours against the sum of the neighbours, which keeps the
# check in integers and avoids floats. An element with no neighbours
# at all is dominant by definition.
class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        count = 0
        n = len(nums)
        for i, value in enumerate(nums):
            neighbours = []
            if i > 0:
                neighbours.append(nums[i - 1])
            if i + 1 < n:
                neighbours.append(nums[i + 1])
            if not neighbours or value * len(neighbours) >= sum(neighbours):
                count += 1
        return count
