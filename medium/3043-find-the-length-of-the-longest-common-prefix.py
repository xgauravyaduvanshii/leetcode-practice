# LeetCode 3043. Find the Length of the Longest Common Prefix — Medium
# https://leetcode.com/problems/find-the-length-of-the-longest-common-prefix/
# Submission 2206394500 — Accepted, Python3
#
# My thinking: a common prefix is just a shared leading run of
# digits, so I put every prefix of every number in arr2 into a set
# (chopping off the last digit at a time) and then, for each number
# in arr1, walk its prefixes from longest to shortest and take the
# first one that is in the set. No leading-zero trouble: the numbers
# are positive, so each prefix is a distinct integer.

from typing import List


class Solution:
    def longestCommonPrefix(self, arr1: List[int], arr2: List[int]) -> int:
        prefs = set()
        for y in arr2:
            while y > 0:
                prefs.add(y)
                y //= 10
        ans = 0
        for x in arr1:
            v = x
            while v > 0:
                if v in prefs:
                    ans = max(ans, len(str(v)))
                    break
                v //= 10
        return ans
