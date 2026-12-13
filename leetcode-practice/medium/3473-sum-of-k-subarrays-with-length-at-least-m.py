# LeetCode 3473. Sum of K Subarrays With Length at Least M — Medium
# https://leetcode.com/problems/sum-of-k-subarrays-with-length-at-least-m/
# Submission 2207453681 — Accepted, Python3

# My thinking: prefix sums turn any subarray sum into pref[i] - pref[j],
# so picking k non-overlapping subarrays of length at least m is a DP
# over the prefix: dp[i][t] is the best sum using t subarrays inside the
# first i elements. Either element i is unused (dp[i-1][t]) or a subarray
# ends at i, starting after some split j <= i - m, giving
# dp[j][t-1] + pref[i] - pref[j]. The second term splits into pref[i]
# plus (dp[j][t-1] - pref[j]), and that bracket only depends on j, so
# I keep a running best[t] over all split points that have become
# eligible as i grows. Only the last m DP rows are ever needed — the
# oldest one is exactly the split point becoming eligible now — so the
# whole thing runs in O(n*k) time and O(m*k) memory.

from collections import deque
from typing import List


class Solution:
    def maxSum(self, nums: List[int], k: int, m: int) -> int:
        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x
        NEG = float("-inf")
        # dp[t]: best sum using t subarrays among the elements seen so far.
        dp = [NEG] * (k + 1)
        dp[0] = 0
        # best[t]: max of dp_at_j[t-1] - pref[j] over eligible split points j.
        best = [NEG] * (k + 1)
        # Last m dp rows; the oldest is the split point eligible at this i.
        rows = deque([dp])
        for i in range(1, n + 1):
            if i - m >= 0:
                row_j = rows[0]
                pj = pref[i - m]
                for t in range(1, k + 1):
                    if row_j[t - 1] != NEG:
                        cand = row_j[t - 1] - pj
                        if cand > best[t]:
                            best[t] = cand
            prev = rows[-1]
            cur = [NEG] * (k + 1)
            cur[0] = 0
            for t in range(1, k + 1):
                take = NEG
                if best[t] != NEG:
                    take = pref[i] + best[t]
                cur[t] = prev[t] if prev[t] > take else take
            rows.append(cur)
            if len(rows) > m:
                rows.popleft()
        return rows[-1][k]
