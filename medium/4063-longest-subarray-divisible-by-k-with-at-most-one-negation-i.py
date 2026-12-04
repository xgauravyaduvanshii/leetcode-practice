# LeetCode 4063. Longest Subarray Divisible by K with At Most One Negation I — Medium
# https://leetcode.com/problems/longest-subarray-divisible-by-k-with-at-most-one-negation-i/
# Submission 2209429261 — Accepted, Python3
#
# My thinking: with prefix sums P, a subarray [l..r) is valid without
# any negation when P[r] and P[l] share the same remainder mod k.
# Negating nums[t] inside it subtracts 2*nums[t] from the sum, so I
# also need P[r] - 2*nums[t] to have the same remainder as P[l] for
# some l <= t. I record the earliest index for each remainder, then
# for each r I check the plain case and every t < r against the
# recorded remainders.
class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:
        n = len(nums)
        P = [0] * (n + 1)
        for i, x in enumerate(nums):
            P[i + 1] = P[i] + x
        first = {0: 0}
        ans = 0
        for r in range(1, n + 1):
            pr = P[r] % k
            if pr in first:
                ans = max(ans, r - first[pr])
            for t in range(r):
                rem = (P[r] - 2 * nums[t]) % k
                l = first.get(rem)
                if l is not None and l <= t:
                    ans = max(ans, r - l)
            if pr not in first:
                first[pr] = r
        return ans
