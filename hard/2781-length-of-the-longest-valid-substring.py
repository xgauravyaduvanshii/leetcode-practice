# LeetCode 2781. Length of the Longest Valid Substring — Hard
# https://leetcode.com/problems/length-of-the-longest-valid-substring/
# Submission 2211236879 — Accepted, Python3
#
# My thinking: I scan the right edge and, for each
# position, check the substrings ending there — every
# forbidden word is at most 10 letters, so I only look
# back 10 places. When one is forbidden I move the left
# edge past its start. The widest window I ever see is
# the answer.

from typing import List


class Solution:
    def longestValidSubstring(self, word: str, forbidden: List[str]) -> int:
        f = set(forbidden)
        n = len(word)
        ans = 0
        left = 0
        for right in range(n):
            for k in range(right, max(left, right - 9) - 1, -1):
                if word[k:right + 1] in f:
                    left = k + 1
                    break
            ans = max(ans, right - left + 1)
        return ans
