# LeetCode 3599. Partition Array to Minimize XOR — Medium
# https://leetcode.com/problems/partition-array-to-minimize-xor/
# Submission 2207864400 — Accepted, Python3 (969/969)
#
# My thinking: the XOR of any subarray is a difference of two
# prefix XORs, so with pre[i] = nums[0] ^ ... ^ nums[i-1] the XOR
# of nums[t..i-1] is pre[i] ^ pre[t]. I build a DP over the number
# of parts: dp[i] is the best (smallest possible largest part-XOR)
# for partitioning the first i elements into the current number of
# parts, and the transition tries every last cut t, taking
# max(dp[t], pre[i] ^ pre[t]). Only the previous row is kept.
# O(k * n^2) time, O(n) space.
from typing import List


class Solution:
    def minXor(self, nums: List[int], k: int) -> int:
        n = len(nums)
        pre = [0] * (n + 1)
        for i, v in enumerate(nums):
            pre[i + 1] = pre[i] ^ v
        INF = float("inf")
        dp = [INF] * (n + 1)
        dp[0] = 0
        for part in range(1, k + 1):
            ndp = [INF] * (n + 1)
            for i in range(part, n + 1):
                best = INF
                for t in range(part - 1, i):
                    cand = max(dp[t], pre[i] ^ pre[t])
                    if cand < best:
                        best = cand
                ndp[i] = best
            dp = ndp
        return dp[n]
