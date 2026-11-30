# LeetCode 3012. Minimize Length of Array Using Operations — Medium
# https://leetcode.com/problems/minimize-length-of-array-using-operations/
# Submission 2206356091 — Accepted, Python3
#
# My thinking: one operation deletes two positive numbers and appends
# their remainder, so the length drops by exactly one each time. Let
# mn be the smallest number. If some number is not a multiple of mn,
# taking its remainder by mn gives a smaller positive number, and
# repeating that Euclidean-style descent lets me shrink the whole
# array down to a single element. Otherwise every number is a
# multiple of mn, so I scale everything down by mn and the minimum
# becomes 1: pairing a 1 with any other number keeps a 1 alive while
# eating one element, and once only 1s are left two of them collapse
# into a 0, so cnt copies of the minimum collapse to (cnt + 1) // 2.

from typing import List


class Solution:
    def minimumArrayLength(self, nums: List[int]) -> int:
        mn = min(nums)
        for x in nums:
            if x % mn:
                return 1
        return (nums.count(mn) + 1) // 2
