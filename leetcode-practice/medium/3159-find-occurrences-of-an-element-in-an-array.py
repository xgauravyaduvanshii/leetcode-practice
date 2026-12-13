# LeetCode 3159. Find Occurrences of an Element in an Array — Medium
# https://leetcode.com/problems/find-occurrences-of-an-element-in-an-array/
# Submission 2206742306 — Accepted, Python3
#
# My thinking: collect the indices where x occurs, in order,
# once. The q-th occurrence (1-based) is then just pos[q - 1],
# and -1 when the list is shorter than q. One pass builds the
# list; every query is O(1).

from typing import List


class Solution:
    def occurrencesOfElement(
        self, nums: List[int], queries: List[int], x: int
    ) -> List[int]:
        pos = [i for i, v in enumerate(nums) if v == x]
        return [pos[q - 1] if q <= len(pos) else -1 for q in queries]
