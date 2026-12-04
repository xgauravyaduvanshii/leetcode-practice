# LeetCode 4113. Game of Divisible Sums — Medium
# https://leetcode.com/problems/game-of-divisible-sums/
# Submission 2209507825 — Accepted, Python3
#
# My thinking: let dp[i] be the best (current player minus other
# player) score difference achievable from the suffix starting at i.
# Taking one or two numbers with sum s: if s is divisible by 3 the
# turn passes, so the difference is s - dp[next]; otherwise the same
# player moves again, so it is s + dp[next]. I take the better of the
# two takes.
class Solution:
    def maxDifference(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [0] * (n + 2)
        for i in range(n - 1, -1, -1):
            s1 = nums[i]
            best = s1 - dp[i + 1] if s1 % 3 == 0 else s1 + dp[i + 1]
            if i + 1 < n:
                s2 = nums[i] + nums[i + 1]
                cand = s2 - dp[i + 2] if s2 % 3 == 0 else s2 + dp[i + 2]
                if cand > best:
                    best = cand
            dp[i] = best
        return dp[0]
