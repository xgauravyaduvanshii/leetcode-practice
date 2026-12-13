# LeetCode 3653. XOR After Range Multiplication Queries I — Medium
# https://leetcode.com/problems/xor-after-range-multiplication-queries-i/
# Submission 2208038140 — Accepted, Python3 (999/999)
#
# My thinking: the limits are small — n and q are at most
# 10^3 — so the straightforward simulation is fast enough:
# each query touches at most n/k + 1 positions, and there are
# at most 10^3 queries, so the total work is at most about
# 10^6 updates. For each query [l, r, k, v] I step idx from l
# to r in increments of k and multiply nums[idx] by v modulo
# 1,000,000,007, exactly as the statement says. After all
# queries I XOR every element together for the answer.
# O(q * n / k) time, O(1) extra space.
class Solution:
    def xorAfterQueries(self, nums: List[int], queries: List[List[int]]) -> int:
        MOD = 10 ** 9 + 7
        for l, r, k, v in queries:
            idx = l
            while idx <= r:
                nums[idx] = (nums[idx] * v) % MOD
                idx += k
        ans = 0
        for x in nums:
            ans ^= x
        return ans
