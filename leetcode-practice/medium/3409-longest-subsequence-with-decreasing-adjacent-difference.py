# LeetCode 3409. Longest Subsequence With Decreasing Adjacent Difference — Medium
# https://leetcode.com/problems/longest-subsequence-with-decreasing-adjacent-difference/
# Submission 2207313569 — Accepted, Python3

# My thinking:
# Only the last value and the last absolute difference matter for what
# can come next, and values are at most 300, so I keep a table over
# (last value, last difference): f[v][d] is the longest valid
# subsequence ending with value v whose last difference is exactly d,
# and suf[v][d] is the best of those with last difference at least d.
# Scanning the array left to right, for the current value v every
# earlier value u is a possible predecessor with difference d = |v-u|:
# it extends any subsequence ending at u with last difference >= d to
# length suf[u][d] + 1, or starts a fresh pair of length 2. I collect
# the best length per d first, then merge them into f[v]; the suffix
# table for v is refreshed by walking down from each changed d and
# stopping as soon as the stored suffix best already covers the new
# length, which keeps the update cheap. A subsequence of length 1 or
# 2 is always valid, so the answer starts at 1.

from typing import List


class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        V = 300
        f = [[0] * (V + 1) for _ in range(V + 1)]
        suf = [[0] * (V + 1) for _ in range(V + 1)]
        seen = [False] * (V + 1)
        seen_vals = []
        ans = 1
        for v in nums:
            cand = {}
            for u in seen_vals:
                d = abs(v - u)
                best = suf[u][d]
                new_len = best + 1 if best else 2
                if new_len > cand.get(d, 0):
                    cand[d] = new_len
            for d, new_len in cand.items():
                if new_len > f[v][d]:
                    f[v][d] = new_len
                    if new_len > ans:
                        ans = new_len
                    for d2 in range(d, -1, -1):
                        if suf[v][d2] >= new_len:
                            break
                        suf[v][d2] = new_len
            if not seen[v]:
                seen[v] = True
                seen_vals.append(v)
        return ans
