# LeetCode 3106. Lexicographically Smallest String After Operations With Constraint — Medium
# https://leetcode.com/problems/lexicographically-smallest-string-after-operations-with-constraint/
# Submission 2206680361 — Accepted, Python3
#
# My thinking: go left to right, spending the budget where it
# matters most. A letter's cyclic distance to 'a' is min(d, 26 -
# d); if the remaining budget covers it, turn it into 'a'. At the
# first letter we cannot afford, move it down by the whole
# remaining budget — that is the smallest letter reachable with
# those moves (moving down never wraps here, since the budget is
# below both d and 26 - d) — and stop, the budget is spent.


class Solution:
    def getSmallestString(self, s: str, k: int) -> str:
        a = list(s)
        rem = k
        for i, ch in enumerate(a):
            d = ord(ch) - 97
            dist = min(d, 26 - d)
            if dist <= rem:
                a[i] = "a"
                rem -= dist
            else:
                a[i] = chr(97 + d - rem)
                rem = 0
                break
        return "".join(a)
