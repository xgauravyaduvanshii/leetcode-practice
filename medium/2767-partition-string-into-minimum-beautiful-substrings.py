# LeetCode 2767. Partition String Into Minimum Beautiful Substrings — Medium
# https://leetcode.com/problems/partition-string-into-minimum-beautiful-substrings/
# Submission 2205255608 — Accepted, Python3
#
# My thinking: a beautiful substring is the binary form of a
# power of 5 with no leading zero, and the string is at most
# 15 long, so there are only seven such strings to look for
# (1, 5, 25, 125, 625, 3125, 15625). Scan from the right: the
# best partition starting at i tries every beautiful prefix
# and adds one to the best partition of the rest.
class Solution:
    def minimumBeautifulSubstrings(self, s: str) -> int:
        beautiful = {"1", "101", "11001", "1111101", "1001110001",
                     "110000110101", "11110100001001"}
        n = len(s)
        INF = 10 ** 9
        dp = [INF] * (n + 1)
        dp[n] = 0
        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n + 1):
                if s[i:j] in beautiful and dp[j] != INF:
                    dp[i] = min(dp[i], 1 + dp[j])
        return dp[0] if dp[0] != INF else -1
