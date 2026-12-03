# LeetCode 3863. Minimum Operations to Sort a String — Medium
# https://leetcode.com/problems/minimum-operations-to-sort-a-string/
# Submission 2208799119 — Accepted, Python3 (1291/1291)
#
# My thinking: one operation sorts a proper substring, never the whole
# string. If s is already sorted the answer is 0. With two characters
# an unsorted string can never be fixed, because the only proper
# substrings are single characters — so the answer is -1. Otherwise
# one operation is enough when the first character is already the
# minimum (sort the rest) or the last is already the maximum (sort the
# front). The hard case is when the minimum sits only at the last
# position and the maximum only at the first: every operation leaves
# one of them stranded at an end, so it takes 3. In every other case
# two operations do it — first move the minimum out of the way, then
# sort the rest.


class Solution:
    def minOperations(self, s: str) -> int:
        ordered = "".join(sorted(s))
        if s == ordered:
            return 0
        if s[0] == ordered[0] or s[-1] == ordered[-1]:
            return 1
        if len(s) == 2:
            return -1
        smallest, largest = ordered[0], ordered[-1]
        if (
            s.count(smallest) == 1
            and s[-1] == smallest
            and s.count(largest) == 1
            and s[0] == largest
        ):
            return 3
        return 2
