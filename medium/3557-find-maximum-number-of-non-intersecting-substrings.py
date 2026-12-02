# LeetCode 3557. Find Maximum Number of Non Intersecting Substrings — Medium
# https://leetcode.com/problems/find-maximum-number-of-non-intersecting-substrings/
# Submission 2207715525 — Accepted, Python3 (747/747)
#
# My thinking: let dp[i] be the best count inside the prefix
# word[:i]. Either the character at i is skipped, giving dp[i],
# or a substring ends at i. For a substring ending at i, the
# best start is the latest previous occurrence of word[i] at
# distance at least 3 — dp is nondecreasing, so the latest start
# leaves the longest prefix and can only help. Only the last
# three occurrences can matter: the latest is at distance >= 1,
# the next at >= 2, the third at >= 3, so one of them is always
# far enough when any valid start exists. Taking dp[j] + 1 for
# that start, or skipping, gives dp[i + 1]; the answer is dp[n].
from typing import List


class Solution:
    def maxSubstrings(self, word: str) -> int:
        n = len(word)
        dp = [0] * (n + 1)
        last = {}
        for i, ch in enumerate(word):
            dp[i + 1] = dp[i]
            occ = last.get(ch, [])
            for j in reversed(occ[-3:]):
                if i - j >= 3:
                    if dp[j] + 1 > dp[i + 1]:
                        dp[i + 1] = dp[j] + 1
                    break
            occ.append(i)
            last[ch] = occ
        return dp[n]
