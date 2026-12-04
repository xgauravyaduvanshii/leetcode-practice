# LeetCode 4040. Minimum Operations to Form Subset Sum I — Medium
# https://leetcode.com/problems/minimum-operations-to-form-subset-sum-i/
# Submission 2209315347 — Accepted, Python3
#
# My thinking: each element may be doubled any number of times and
# then halved any number of times (all multiplications must come
# before the divisions), so for one element I list every value it
# can reach together with the cheapest operation count for that
# value: doublings while the value stays within `sum`, then
# halvings down to 1. With those per-element options the problem
# becomes a 0/1 knapsack over the target sum: dp[s] is the minimum
# operations to reach sum s using the elements seen so far, and
# each element either stays unused or contributes one of its
# reachable values at its cost. If the target stays unreachable
# the answer is -1.
class Solution:
    def minOperations(self, nums: list[int], sum: int) -> int:
        INF = 10 ** 9
        dp = [INF] * (sum + 1)
        dp[0] = 0
        for x in nums:
            opts = {}
            v = x
            c = 0
            while v <= sum:
                if c < opts.get(v, INF):
                    opts[v] = c
                v *= 2
                c += 1
            v = x // 2
            c = 1
            while v > 0:
                if c < opts.get(v, INF):
                    opts[v] = c
                v //= 2
                c += 1
            ndp = dp[:]
            for s in range(sum + 1):
                if dp[s] == INF:
                    continue
                for v, c in opts.items():
                    if s + v <= sum and dp[s] + c < ndp[s + v]:
                        ndp[s + v] = dp[s] + c
            dp = ndp
        return dp[sum] if dp[sum] != INF else -1
