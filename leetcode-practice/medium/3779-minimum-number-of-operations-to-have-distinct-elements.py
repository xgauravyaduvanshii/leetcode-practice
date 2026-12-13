# LeetCode 3779. Minimum Number of Operations to Have Distinct Elements — Medium
# https://leetcode.com/problems/minimum-number-of-operations-to-have-distinct-elements/
# Submission 2208440855 — Accepted, Python3 (728/728)
#
# My thinking: the array becomes distinct exactly when every
# duplicate pair has been removed, and one operation deletes the
# first three elements. A duplicate pair at positions i < j survives
# only while i is still in the array, so the last pair to disappear
# is the one whose earlier index is largest — call it m. I need
# enough operations to delete past index m, which is m // 3 + 1;
# if no value repeats at all, zero operations are needed.
from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        last = {}
        second_last_max = -1
        for i, x in enumerate(nums):
            if x in last:
                second_last_max = max(second_last_max, last[x])
            last[x] = i
        if second_last_max == -1:
            return 0
        return second_last_max // 3 + 1
