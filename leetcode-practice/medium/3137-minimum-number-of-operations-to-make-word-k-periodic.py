# LeetCode 3137. Minimum Number of Operations to Make Word K-Periodic — Medium
# https://leetcode.com/problems/minimum-number-of-operations-to-make-word-k-periodic/
# Submission 2206723845 — Accepted, Python3
#
# My thinking: split the word into blocks of length k. The final
# word repeats one block, so every block must become that block —
# keeping the most frequent block costs the fewest changes. The
# answer is the number of blocks minus the largest block
# frequency.


class Solution:
    def minimumOperationsToMakeKPeriodic(self, word: str, k: int) -> int:
        freq = {}
        total = 0
        for i in range(0, len(word), k):
            block = word[i:i + k]
            freq[block] = freq.get(block, 0) + 1
            total += 1
        return total - max(freq.values())
