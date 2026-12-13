# LeetCode 2914. Minimum Number of Changes to Make Binary String Beautiful — Medium
# https://leetcode.com/problems/minimum-number-of-changes-to-make-binary-string-beautiful/
# Submission 2206012971 — Accepted, Python3
#
# My thinking: a beautiful string splits into even-length blocks of
# equal characters, and cutting it into blocks of two is always
# enough — so I look at each pair (s[0], s[1]), (s[2], s[3]), and
# so on. A pair with two different characters needs exactly one
# change, and pairs never interfere with each other, so the answer
# is just the count of mixed pairs.
class Solution:
    def minChanges(self, s: str) -> int:
        changes = 0
        for i in range(0, len(s), 2):
            if s[i] != s[i + 1]:
                changes += 1
        return changes
