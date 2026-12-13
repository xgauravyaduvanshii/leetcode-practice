# LeetCode 4090. Count Magical Substring Pairs I — Medium
# https://leetcode.com/problems/count-magical-substring-pairs-i/
# Submission 2209469654 — Accepted, Python3
#
# My thinking: for a split after j, a magical pair needs the left
# part s[i..j] and the right part s[j+1..k] to have the same number
# of distinct characters. I precompute right[start][d], the number of
# substrings starting at `start` with exactly d distinct characters.
# Then for each left start i and split j I add right[j+1][d], where d
# is the distinct count of s[i..j]. Summing over all i, j counts
# every triplet once.
class Solution:
    def countMagicalPairs(self, s: str) -> int:
        n = len(s)
        right = [[0] * 27 for _ in range(n + 1)]
        for start in range(n):
            freq = [0] * 26
            distinct = 0
            for end in range(start, n):
                c = ord(s[end]) - 97
                if freq[c] == 0:
                    distinct += 1
                freq[c] += 1
                right[start][distinct] += 1
        ans = 0
        for i in range(n):
            freq = [0] * 26
            distinct = 0
            for j in range(i, n - 1):
                c = ord(s[j]) - 97
                if freq[c] == 0:
                    distinct += 1
                freq[c] += 1
                ans += right[j + 1][distinct]
        return ans
