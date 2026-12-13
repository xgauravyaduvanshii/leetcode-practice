# LeetCode 3076. Shortest Uncommon Substring in an Array — Medium
# https://leetcode.com/problems/shortest-uncommon-substring-in-an-array/
# Submission 2206415676 — Accepted, Python3
#
# My thinking: the strings are short (at most 20 characters, at
# most 100 of them), so I can afford to be direct. For each string I
# try lengths from 1 upward; among the substrings of that length I
# take them in lexicographic order and keep the first one that does
# not occur in any other string. The first length that yields one
# is the shortest, and the sorted order makes it the smallest of
# that length; if no length works the answer is empty.

from typing import List


class Solution:
    def shortestUncommonSubstring(self, arr: List[str]) -> List[str]:
        n = len(arr)
        ans = []
        for i, s in enumerate(arr):
            found = ""
            for length in range(1, len(s) + 1):
                subs = sorted({s[j : j + length] for j in range(len(s) - length + 1)})
                for t in subs:
                    if all(t not in arr[j] for j in range(n) if j != i):
                        found = t
                        break
                if found:
                    break
            ans.append(found)
        return ans
