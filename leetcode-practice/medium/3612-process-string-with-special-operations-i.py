# LeetCode 3612. Process String with Special Operations I — Medium
# https://leetcode.com/problems/process-string-with-special-operations-i/
# Submission 2207877253 — Accepted, Python3 (969/969)
#
# My thinking: the operations are a direct simulation over the
# string, left to right. A lowercase letter is appended, '*'
# drops the last character if there is one, '#' duplicates the
# whole current result, and '%' reverses it. The input is at
# most 20 characters, so the result stays small and a plain list
# is fast enough; I rebuild the list on '#' (res + res) rather
# than extending in place, so the doubling is unambiguous.
# O(|s| * |result|) time, O(|result|) space.
class Solution:
    def processStr(self, s: str) -> str:
        res = []
        for ch in s:
            if ch == "*":
                if res:
                    res.pop()
            elif ch == "#":
                res = res + res
            elif ch == "%":
                res.reverse()
            else:
                res.append(ch)
        return "".join(res)
