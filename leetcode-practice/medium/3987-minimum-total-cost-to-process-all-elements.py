# LeetCode 3987. Minimum Total Cost to Process All Elements — Medium
# https://leetcode.com/problems/minimum-total-cost-to-process-all-elements/
# Submission 2209150475 — Accepted, Python3
#
# My thinking: the balance starts at k and I walk through the
# numbers in order: whenever the balance is below the next number
# I must buy operations, each one adding k to the balance, and I
# buy exactly as many as needed — buying more can never help,
# because operations only get more expensive later (the i-th
# operation costs i). After paying, the balance drops by the
# number itself. Once I know the total number of operations T, the
# total cost is just 1 + 2 + ... + T, taken modulo 1e9 + 7.
class Solution:
    def minimumCost(self, nums: list[int], k: int) -> int:
        MOD = 10 ** 9 + 7
        res = k
        total_ops = 0
        for x in nums:
            if res < x:
                ops = (x - res + k - 1) // k
                total_ops += ops
                res += ops * k
            res -= x
        return (total_ops * (total_ops + 1) // 2) % MOD
