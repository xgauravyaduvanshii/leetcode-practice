# LeetCode 2938. Separate Black and White Balls — Medium
# https://leetcode.com/problems/separate-black-and-white-balls/
# Submission 2206043587 — Accepted, Python3
#
# My thinking: the balls only need to end up with all the 0s before
# all the 1s, and swapping neighbours is the only move — so every
# '0' has to hop left past each '1' standing before it. I walk the
# string once, count the 1s seen so far, and add that count to the
# answer for every 0 I meet: that is exactly the number of swaps.
class Solution:
    def minimumSteps(self, s: str) -> int:
        ones = 0
        ans = 0
        for ch in s:
            if ch == '1':
                ones += 1
            else:
                ans += ones
        return ans
