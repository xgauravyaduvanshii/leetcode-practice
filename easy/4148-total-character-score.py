# LeetCode 4148. Total Character Score — Easy
# https://leetcode.com/problems/total-character-score/
# Submission 2220993353 — Accepted, Python3
#
# My thinking: I keep a limit for each allowed character and
# count how many times I have seen it while scanning the word.
# An occurrence earns a point only while its count is still
# within that character's limit.


class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        lim = dict(zip(chars, limits))
        seen = {}
        total = 0
        for ch in word:
            if ch in lim:
                seen[ch] = seen.get(ch, 0) + 1
                if seen[ch] <= lim[ch]:
                    total += 1
        return total
