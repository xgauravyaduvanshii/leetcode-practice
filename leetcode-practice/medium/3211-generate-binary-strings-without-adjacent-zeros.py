# LeetCode 3211. Generate Binary Strings Without Adjacent Zeros — Medium
# https://leetcode.com/problems/generate-binary-strings-without-adjacent-zeros/
# Submission 2206769102 — Accepted, Python3
#
# My thinking: build the strings left to right by DFS — at
# each position "1" is always allowed, "0" only when the
# previous character is not "0". Every valid string is reached
# exactly once, and the DFS order ("1" branch first) matches
# the required output order.

from typing import List


class Solution:
    def validStrings(self, n: int) -> List[str]:
        res = []
        def dfs(cur):
            if len(cur) == n:
                res.append(cur)
                return
            dfs(cur + "1")
            if not cur or cur[-1] != "0":
                dfs(cur + "0")
        dfs("")
        return res
