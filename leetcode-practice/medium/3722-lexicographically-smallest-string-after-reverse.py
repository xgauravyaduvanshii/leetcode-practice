# LeetCode 3722. Lexicographically Smallest String After Reverse — Medium
# https://leetcode.com/problems/lexicographically-smallest-string-after-reverse/
# Submission 2208198619 — Accepted, Python3 (999/999)
#
# My thinking: the operation must reverse either the first
# k characters or the last k characters for some k from 1
# to n, and exactly one operation is performed. There are
# only 2n candidates, so I simply try them all: for every
# k I build the string with the first k characters
# reversed and the string with the last k characters
# reversed, and I keep the lexicographically smallest
# result, starting from the original string (k = n on
# either side can leave it unchanged, and k = 1 never
# changes anything). O(n^2) time for the n string builds,
# O(n) extra space.
class Solution:
    def lexSmallest(self, s: str) -> str:
        n = len(s)
        best = s
        for k in range(1, n + 1):
            cand = s[:k][::-1] + s[k:]
            if cand < best:
                best = cand
            cand = s[:n - k] + s[n - k:][::-1]
            if cand < best:
                best = cand
        return best
