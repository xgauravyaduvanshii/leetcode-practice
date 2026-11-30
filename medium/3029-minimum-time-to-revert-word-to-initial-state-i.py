# LeetCode 3029. Minimum Time to Revert Word to Initial State I — Medium
# https://leetcode.com/problems/minimum-time-to-revert-word-to-initial-state-i/
# Submission 2206380602 — Accepted, Python3
#
# My thinking: after t seconds the first t*k characters are gone and
# t*k freely chosen characters sit at the end, so the word can be
# back to the original exactly when the surviving suffix
# word[t*k:] matches the matching prefix word[:n - t*k] — the added
# characters just copy the rest. Once t*k reaches n the whole word
# has been replaced and any t that large works, so I try t = 1, 2,
# ... and take the first one that fits.

class Solution:
    def minimumTimeToInitialState(self, word: str, k: int) -> int:
        n = len(word)
        t = 1
        while True:
            removed = t * k
            if removed >= n:
                return t
            if word[removed:] == word[: n - removed]:
                return t
            t += 1
