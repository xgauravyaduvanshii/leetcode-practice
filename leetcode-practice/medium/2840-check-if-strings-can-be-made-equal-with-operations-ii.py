# LeetCode 2840. Check if Strings Can be Made Equal With Operations II — Medium
# https://leetcode.com/problems/check-if-strings-can-be-made-equal-with-operations-ii/
# Submission 2205349106 — Accepted, Python3
#
# My thinking: a swap is allowed only between indices of
# the same parity, so characters can move freely within the
# even positions and within the odd positions, but never
# between the two groups. The strings can be made equal
# exactly when the multiset of characters at even positions
# matches and the multiset at odd positions matches.
class Solution:
    def checkStrings(self, s1: str, s2: str) -> bool:
        return sorted(s1[::2]) == sorted(s2[::2]) and sorted(s1[1::2]) == sorted(s2[1::2])
