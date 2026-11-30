# LeetCode 3144. Minimum Substring Partition of Equal Character Frequency — Medium
# https://leetcode.com/problems/minimum-substring-partition-of-equal-character-frequency/
# Submission 2206732105 — Accepted, Python3
#
# My thinking: a substring is balanced when every distinct
# letter in it occurs the same number of times — that is, length
# == max frequency * number of distinct letters. DP over split
# positions: from each reachable start, extend the end while
# tracking the frequencies, and take a transition whenever the
# current substring is balanced. Single letters are always
# balanced, so the DP always reaches the end.


class Solution:
    def minimumSubstringsInPartition(self, s: str) -> int:
        n = len(s)
        INF = 10**9
        dp = [INF] * (n + 1)
        dp[0] = 0
        for j in range(n):
            if dp[j] == INF:
                continue
            freq = [0] * 26
            distinct = 0
            maxf = 0
            for i in range(j, n):
                c = ord(s[i]) - 97
                if freq[c] == 0:
                    distinct += 1
                freq[c] += 1
                if freq[c] > maxf:
                    maxf = freq[c]
                if maxf * distinct == i - j + 1:
                    if dp[j] + 1 < dp[i + 1]:
                        dp[i + 1] = dp[j] + 1
        return dp[n]
