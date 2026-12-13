# LeetCode 3179. Find the N-th Value After K Seconds — Medium
# https://leetcode.com/problems/find-the-n-th-value-after-k-seconds/
# Submission 2206753082 — Accepted, Python3
#
# My thinking: each second replaces the array by its prefix
# sums, starting from all ones. After k seconds the n-th value
# is the binomial coefficient C(n + k - 1, k) — the number of
# ways to distribute k increments among the first n positions.
# It is computed with Pascal's triangle in O(n*k) time, all mod
# 1e9+7, reading off row n + k - 1, column k.


class Solution:
    def valueAfterKSeconds(self, n: int, k: int) -> int:
        MOD = 10**9 + 7
        N = n + k - 1
        C = [0] * (N + 1)
        C[0] = 1
        for i in range(1, N + 1):
            for j in range(i, 0, -1):
                C[j] = (C[j] + C[j - 1]) % MOD
        return C[k]
