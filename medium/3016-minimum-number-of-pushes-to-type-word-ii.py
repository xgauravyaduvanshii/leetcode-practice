# LeetCode 3016. Minimum Number of Pushes to Type Word II — Medium
# https://leetcode.com/problems/minimum-number-of-pushes-to-type-word-ii/
# Submission 2206362999 — Accepted, Python3
#
# My thinking: only how often each letter appears matters, not the
# order of the word. The eight most frequent letters can each sit
# first on a key and cost one push, the next eight cost two pushes,
# then three, then four, so I sort the frequencies from largest to
# smallest and charge the i-th letter (i // 8 + 1) pushes per
# occurrence.

from collections import Counter


class Solution:
    def minimumPushes(self, word: str) -> int:
        freqs = sorted(Counter(word).values(), reverse=True)
        return sum(f * (i // 8 + 1) for i, f in enumerate(freqs))
