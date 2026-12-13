# LeetCode 3937. Minimum Operations to Make Array Modulo Alternating I — Medium
# https://leetcode.com/problems/minimum-operations-to-make-array-modulo-alternating-i/
# Submission 2208911379 — Accepted, Python3 (655/655 testcases)
#
# My thinking: changing an element by 1 moves its residue by 1
# modulo k, so turning a residue r into a target residue t costs
# the circular distance between them — the cheaper of walking
# forward from r to t or backward, min((r - t) % k, (t - r) % k).
# Even and odd positions are independent once the two target
# residues x and y are fixed, so I first add up, for every residue
# t, what all the even positions would cost to reach t and what all
# the odd positions would cost, then I try every pair of distinct
# residues (x, y) and keep the cheapest even-cost[x] + odd-cost[y].
# With k at most 100 that is 100 * 100 pairs, each answered in
# constant time from the two precomputed tables.
class Solution:
    def minOperations(self, nums: list[int], k: int) -> int:
        even_cost = [0] * k
        odd_cost = [0] * k
        for i, v in enumerate(nums):
            r = v % k
            for t in range(k):
                d = (r - t) % k
                d = min(d, k - d)
                if i % 2 == 0:
                    even_cost[t] += d
                else:
                    odd_cost[t] += d
        return min(
            even_cost[x] + odd_cost[y]
            for x in range(k)
            for y in range(k)
            if x != y
        )
