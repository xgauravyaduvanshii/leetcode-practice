# LeetCode 4102. Count Valid Substrings I — Medium
# https://leetcode.com/problems/count-valid-substrings-i/
# Submission 2209484295 — Accepted, Python3
#
# My thinking: a substring is valid when it does not contain "abc"
# as a substring. For each right end r I keep p, the start of the
# latest "abc" ending at or before r. A substring ending at r is
# valid exactly when its start is after p, and there are r - p such
# starts, so I add r - p to the answer.
class Solution:
    def countValidSubstrings(self, s: str) -> int:
        ans = 0
        p = -1
        for r in range(len(s)):
            if r >= 2 and s[r - 2:r + 1] == "abc":
                p = r - 2
            ans += r - p
        return ans
