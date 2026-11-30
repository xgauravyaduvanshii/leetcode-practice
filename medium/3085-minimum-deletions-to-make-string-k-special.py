# LeetCode 3085. Minimum Deletions to Make String K-Special — Medium
# https://leetcode.com/problems/minimum-deletions-to-make-string-k-special/
# Submission 2206543311 — Accepted, Python3
#
# My thinking: only the frequencies of the letters matter, so sort
# them. Try each distinct frequency x as the lowest frequency we
# keep: every letter rarer than x is deleted entirely, and every
# letter more frequent than x + k is trimmed down to x + k. The
# cheapest choice of x is the answer — any k-special string has
# some lowest kept frequency, and trimming to that target is the
# cheapest way to reach it.

from collections import Counter


class Solution:
    def minimumDeletions(self, word: str, k: int) -> int:
        freq = sorted(Counter(word).values())
        return min(
            sum(freq[:i]) + sum(max(0, y - x - k) for y in freq[i + 1:])
            for i, x in enumerate(freq)
        )
