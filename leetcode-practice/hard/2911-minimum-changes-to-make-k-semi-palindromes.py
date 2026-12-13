# LeetCode 2911. Minimum Changes to Make K Semi-palindromes — Hard
# https://leetcode.com/problems/minimum-changes-to-make-k-semi-palindromes/
# Submission 2211268214 — Accepted, Python3
#
# My thinking: for every substring I try each divisor
# of its length and count the changes needed to make
# every d-step group a palindrome; the cheapest divisor
# wins. Then a knapsack DP splits the string into exactly
# k pieces, adding the cheapest cost of each piece.

class Solution:
    def minimumChanges(self, s: str, k: int) -> int:
        n = len(s)
        INF = 10 ** 9
        cost = [[INF] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                L = j - i + 1
                best = INF
                for d in range(1, L):
                    if L % d != 0:
                        continue
                    cur = 0
                    for off in range(d):
                        chars = [s[t] for t in range(i + off, j + 1, d)]
                        lo, hi = 0, len(chars) - 1
                        while lo < hi:
                            if chars[lo] != chars[hi]:
                                cur += 1
                            lo += 1
                            hi -= 1
                    if cur < best:
                        best = cur
                cost[i][j] = best
        dp = [[INF] * (k + 1) for _ in range(n + 1)]
        dp[0][0] = 0
        for i in range(1, n + 1):
            for j in range(1, k + 1):
                for p in range(i - 1):
                    if dp[p][j - 1] < INF and cost[p][i - 1] < INF:
                        v = dp[p][j - 1] + cost[p][i - 1]
                        if v < dp[i][j]:
                            dp[i][j] = v
        return dp[n][k]
