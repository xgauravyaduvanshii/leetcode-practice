# LeetCode 3675. Minimum Operations to Transform String — Medium
# https://leetcode.com/problems/minimum-operations-to-transform-string/
# Submission 2208076232 — Accepted, Python3 (952/952)
#
# My thinking: one operation advances every copy of a chosen
# letter by one step (circularly), so a letter c needs
# (26 - (ord(c) - 97)) % 26 operations to reach 'a' — 'a'
# needs 0, 'z' needs 1, 'y' needs 2, and so on. Advancing
# the letter that is farthest from 'a' first lets every other
# letter merge into it on the way (once two letters become
# equal they move together), so no letter ever needs more
# operations than the farthest one, and the farthest one
# needs exactly its own distance. The answer is therefore
# simply the largest circular forward distance of any letter
# to 'a'. O(n) time, O(1) extra space.
class Solution:
    def minOperations(self, s: str) -> int:
        return max((26 - (ord(c) - 97)) % 26 for c in s)
