# LeetCode 3129. Find All Possible Stable Binary Arrays I — Medium
# https://leetcode.com/problems/find-all-possible-stable-binary-arrays-i/
# Submission 2206717451 — Accepted, Python3
#
# My thinking: count arrays by their last run. A[z][o] counts
# stable arrays with z zeroes and o ones ending in 0, B[z][o]
# the same ending in 1. An array ending in 0 is a shorter array
# ending in 1 followed by a run of 1..limit zeroes, so A[z][o] is
# a sliding window sum of B over the last `limit` rows — kept in
# O(1) with prefix sums prefB (and symmetrically prefA for B).
# The single-run base cases (all zeroes, or all ones, within the
# limit) add one each. Everything mod 1e9+7.

MOD = 10**9 + 7


class Solution:
    def numberOfStableArrays(self, zero: int, one: int, limit: int) -> int:
        A = [[0] * (one + 1) for _ in range(zero + 1)]
        B = [[0] * (one + 1) for _ in range(zero + 1)]
        prefB = [[0] * (one + 1) for _ in range(zero + 1)]
        prefA = [[0] * (one + 1) for _ in range(zero + 1)]
        for z in range(zero + 1):
            for o in range(one + 1):
                if z == 0 and o == 0:
                    continue
                if z > 0:
                    total = prefB[z - 1][o]
                    if z - limit - 1 >= 0:
                        total -= prefB[z - limit - 1][o]
                    val = total
                    if o == 0 and z <= limit:
                        val += 1
                    A[z][o] = val % MOD
                if o > 0:
                    total = prefA[z][o - 1]
                    if o - limit - 1 >= 0:
                        total -= prefA[z][o - limit - 1]
                    val = total
                    if z == 0 and o <= limit:
                        val += 1
                    B[z][o] = val % MOD
                prefB[z][o] = ((prefB[z - 1][o] if z > 0 else 0) + B[z][o]) % MOD
                prefA[z][o] = ((prefA[z][o - 1] if o > 0 else 0) + A[z][o]) % MOD
        return (A[zero][one] + B[zero][one]) % MOD
