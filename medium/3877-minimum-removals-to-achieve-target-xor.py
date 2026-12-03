# LeetCode 3877. Minimum Removals to Achieve Target XOR — Medium
# https://leetcode.com/problems/minimum-removals-to-achieve-target-xor/
# Submission 2208855677 — Accepted, Python3 (1049/1049)
#
# My thinking: let total be the XOR of all the numbers. If the removed
# elements XOR to some value r, the remaining elements XOR to total ^ r,
# so I need total ^ r == target, which means the removed elements must
# XOR to exactly total ^ target. That turns the problem into: pick the
# fewest elements whose XOR is a fixed value. I track, for every XOR
# value reachable so far, the smallest number of elements that produce
# it — a dictionary from XOR value to minimum removals. Each number is
# either skipped or taken (XORed in, costing one more removal). Every
# number is below 2^14, so there are at most 16384 reachable XOR values
# and the table stays small. If the needed XOR is never reached, the
# answer is -1.
from typing import List


class Solution:
    def minRemovals(self, nums: List[int], target: int) -> int:
        total = 0
        for x in nums:
            total ^= x
        need = total ^ target

        # dp[value]: fewest removed elements whose XOR is value.
        dp = {0: 0}
        for x in nums:
            new_dp = dict(dp)
            for value, count in dp.items():
                nxt = value ^ x
                if count + 1 < new_dp.get(nxt, len(nums) + 1):
                    new_dp[nxt] = count + 1
            dp = new_dp
        return dp.get(need, -1)
