# LeetCode 3316. Find Maximum Removals From Source String — Medium
# https://leetcode.com/problems/find-maximum-removals-from-source-string/
# Submission 2207104686 — Accepted, Python3

# My thinking:
# A set of target indices can be removed exactly when the pattern still
# matches in what is left, so the best I can do is remove every target
# index except the ones some matching of the pattern is forced to use.
# I therefore find the matching of the pattern into the source that
# uses the fewest target indices: a one-dimensional DP over the pattern
# prefix, scanning the source once, where matching a source character
# costs 1 if its index is a target and 0 otherwise. The answer is the
# number of target indices minus that minimum cost.

from typing import List


class Solution:
    def maxRemovals(self, source: str, pattern: str, targetIndices: List[int]) -> int:
        targets = set(targetIndices)
        m = len(pattern)
        INF = float("inf")
        dp = [INF] * (m + 1)
        dp[0] = 0
        for i, ch in enumerate(source):
            cost = 1 if i in targets else 0
            for j in range(m - 1, -1, -1):
                if ch == pattern[j] and dp[j] != INF:
                    dp[j + 1] = min(dp[j + 1], dp[j] + cost)
        return len(targetIndices) - dp[m]
