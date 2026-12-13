# LeetCode 4104. Count Valid Substrings II — Medium
# https://leetcode.com/problems/count-valid-substrings-ii/
# Submission 2209491228 — Accepted, Python3
#
# My thinking: a substring is valid when it does not contain "abc"
# as a subsequence. For each right end r I keep p, the start of the
# latest a...b...c triple ending at or before r: last_a tracks the
# latest 'a', best_ab is that 'a' once a 'b' follows it, and a 'c'
# promotes best_ab to p. A substring ending at r contains such a
# triple exactly when its start is at or before p, so the valid ones
# ending at r number r - p.
class Solution:
    def countValidSubstrings(self, s: str) -> int:
        ans = 0
        last_a = -1
        best_ab = -1
        p = -1
        for r, ch in enumerate(s):
            if ch == 'a':
                last_a = r
            elif ch == 'b':
                if last_a != -1:
                    best_ab = last_a
            elif ch == 'c':
                if best_ab != -1:
                    p = best_ab
            ans += r - p
        return ans
