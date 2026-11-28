# LeetCode 2770. Maximum Number of Jumps to Reach the Last Index — Medium
# https://leetcode.com/problems/maximum-number-of-jumps-to-reach-the-last-index/
# Submission 2205261199 — Accepted, Python3
#
# My thinking: dp[i] is the most jumps with which index i can
# be reached (unreachable is -inf). From every reachable i,
# try every later j whose value is within target of nums[i]
# and relax dp[j]. The answer is dp[n-1], or -1 when the last
# index stays unreachable.
class Solution:
    def maximumJumps(self, nums: list[int], target: int) -> int:
        n = len(nums)
        NEG = -10 ** 9
        dp = [NEG] * n
        dp[0] = 0
        for j in range(1, n):
            for i in range(j):
                if dp[i] != NEG and abs(nums[j] - nums[i]) <= target:
                    dp[j] = max(dp[j], dp[i] + 1)
        return dp[n - 1] if dp[n - 1] != NEG else -1
