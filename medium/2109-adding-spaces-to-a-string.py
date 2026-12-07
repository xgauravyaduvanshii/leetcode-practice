# LeetCode 2109. Adding Spaces to a String — Medium
# https://leetcode.com/problems/adding-spaces-to-a-string/
# Submission 2211408247 — Accepted, Python3
#
# My thinking: I cut the string at each given index and
# join the pieces back with single spaces between them.

from typing import List


class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        parts = []
        prev = 0
        for space in spaces:
            parts.append(s[prev:space])
            parts.append(" ")
            prev = space
        parts.append(s[prev:])
        return "".join(parts)
