# LeetCode 3853. Merge Close Characters — Medium
# https://leetcode.com/problems/merge-close-characters/
# Submission 2208734974 — Accepted, Python3 (1051/1051)
#
# My thinking: merges always take the pair with the smallest left
# index, and for that left index the smallest right index, deleting
# the right character. So I scan from the left for the first
# character that has an equal character within distance k, delete
# that nearest equal character to its right, and repeat until a
# full scan finds no such pair. After deleting at position j, only
# left indices from j - k onwards can have gained or lost a close
# partner — a pair further left cannot involve j or anything that
# moved — so the next scan restarts there instead of from the very
# beginning, which gives the same result as rescanning from the
# start every time.
class Solution:
    def mergeCharacters(self, s: str, k: int) -> str:
        chars = list(s)
        start = 0
        while True:
            merged = False
            i = start
            while i < len(chars):
                j = i + 1
                limit = min(i + k, len(chars) - 1)
                while j <= limit and chars[j] != chars[i]:
                    j += 1
                if j <= limit:
                    del chars[j]
                    start = max(0, j - k)
                    merged = True
                    break
                i += 1
            if not merged:
                return "".join(chars)
