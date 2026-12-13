# LeetCode 2957. Remove Adjacent Almost-Equal Characters — Medium
# https://leetcode.com/problems/remove-adjacent-almost-equal-characters/
# Submission 2206133070 — Accepted, Python3
#
# My thinking: scan left to right. Whenever two neighbours differ
# by at most 1 they are almost equal, so I change the right one
# (one operation) and skip past it — the changed character can then
# never clash with the next one, so each operation fixes its pair
# for good and the greedy count is minimal.
class Solution:
    def removeAlmostEqualCharacters(self, word: str) -> int:
        ans = 0
        i = 1
        while i < len(word):
            if abs(ord(word[i]) - ord(word[i - 1])) <= 1:
                ans += 1
                i += 2
            else:
                i += 1
        return ans
