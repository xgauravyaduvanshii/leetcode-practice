# LeetCode 3163. String Compression III — Medium
# https://leetcode.com/problems/string-compression-iii/
# Submission 2206744141 — Accepted, Python3
#
# My thinking: walk the word run by run — a maximal stretch of
# the same letter. A run of length r is written in chunks of at
# most 9 ("9x", then the remainder), because a single count digit
# cannot exceed 9; the remainder chunk is emitted the same way.
# Concatenating the chunks in order is the whole compression.


class Solution:
    def compressedString(self, word: str) -> str:
        res = []
        i = 0
        n = len(word)
        while i < n:
            j = i
            while j < n and word[j] == word[i]:
                j += 1
            run = j - i
            while run > 0:
                k = min(9, run)
                res.append(str(k))
                res.append(word[i])
                run -= k
            i = j
        return "".join(res)
