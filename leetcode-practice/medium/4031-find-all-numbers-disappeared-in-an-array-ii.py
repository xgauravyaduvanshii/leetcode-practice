# LeetCode 4031. Find All Numbers Disappeared in an Array II — Medium
# https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array-ii/
# Submission 2209300518 — Accepted, Python3
#
# My thinking: put every number from nums into a set, then sweep
# the range lower..upper once. Consecutive integers that are all
# missing belong to one range, so I open a range at the first
# missing integer and close it (as [start, x-1]) at the first
# present integer after it; a range still open at the end closes
# at upper. If nothing is missing the answer is empty.
class Solution:
    def findDisappearedNumbers(self, nums: list[int], lower: int, upper: int) -> list[list[int]]:
        present = set(nums)
        res = []
        start = None
        for x in range(lower, upper + 1):
            if x not in present:
                if start is None:
                    start = x
            elif start is not None:
                res.append([start, x - 1])
                start = None
        if start is not None:
            res.append([start, upper])
        return res
