# LeetCode 3784. Minimum Deletion Cost to Make All Characters Equal — Medium
# https://leetcode.com/problems/minimum-deletion-cost-to-make-all-characters-equal/
# Submission 2208536134 — Accepted, Python3 (675/675)
#
# My thinking: the final string must be non-empty and all one letter,
# so I pick a letter to keep and delete everything else. Keeping a
# letter c costs the total cost of all characters minus the cost of
# the c's I keep (deleting the rest is forced). To pay the least I
# keep the letter whose characters have the largest total cost, and
# the answer is the total cost minus that largest kept sum.
from typing import List


class Solution:
    def minCost(self, s: str, cost: List[int]) -> int:
        total = sum(cost)
        keep = {}
        for ch, c in zip(s, cost):
            keep[ch] = keep.get(ch, 0) + c
        return total - max(keep.values())
