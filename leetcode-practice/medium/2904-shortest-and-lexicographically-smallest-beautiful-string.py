# LeetCode 2904. Shortest and Lexicographically Smallest Beautiful String — Medium
# https://leetcode.com/problems/shortest-and-lexicographically-smallest-beautiful-string/
# Submission 2205994591 — Accepted, Python3
#
# My thinking: for each starting index I walk right counting ones
# and stop at the first substring holding exactly k of them — any
# longer one from the same start can only lose. I keep the shortest
# candidate, breaking ties by taking the lexicographically smaller
# string, and return "" when no substring has k ones.
class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:
        n = len(s)
        best = None
        for i in range(n):
            cnt = 0
            for j in range(i, n):
                if s[j] == '1':
                    cnt += 1
                if cnt == k:
                    cand = s[i:j + 1]
                    if best is None or len(cand) < len(best) or (len(cand) == len(best) and cand < best):
                        best = cand
                    break
        return best if best is not None else ""
