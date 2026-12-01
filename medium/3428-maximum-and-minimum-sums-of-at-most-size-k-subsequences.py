# LeetCode 3428. Maximum and Minimum Sums of at Most Size K Subsequences — Medium
# https://leetcode.com/problems/maximum-and-minimum-sums-of-at-most-size-k-subsequences/
# Submission 2207347984 — Accepted, Python3

# My thinking:
# Sort the array first. For an element to be the minimum of a
# subsequence, the other members must come from the larger elements to
# its right; for it to be the maximum, they must come from the smaller
# elements to its left. So each element nums[i] contributes
# nums[i] * (S(n - 1 - i) + S(i)), where S(m) is the number of ways to
# pick at most k - 1 elements out of m, i.e. sum_{t<k} C(m, t). That
# sum follows a one-step recurrence, S(m + 1) = 2 * S(m) - C(m, k - 1),
# because each term C(m + 1, t) splits into C(m, t) + C(m, t - 1), and
# the C(m, k - 1) term itself updates by one multiply and one modular
# inverse. One linear sweep therefore gives every S(m), and the whole
# answer is a single pass over the sorted array, all modulo 10^9 + 7.

from typing import List

MOD = 10**9 + 7


class Solution:
    def minMaxSums(self, nums: List[int], k: int) -> int:
        nums.sort()
        n = len(nums)
        K = k - 1
        inv = [0] * (n + 2)
        for i in range(1, n + 2):
            inv[i] = pow(i, MOD - 2, MOD)
        # ssum[m] = sum_{t=0}^{K} C(m, t) mod MOD.
        ssum = [0] * n
        s = 1
        c = 1 if K == 0 else 0  # c = C(m, K) for the current m.
        ssum[0] = 1
        for m in range(n - 1):
            s = (2 * s - c) % MOD
            if K == 0:
                c = 1
            elif m + 1 < K:
                c = 0
            elif m + 1 == K:
                c = 1
            else:
                c = c * (m + 1) % MOD * inv[m + 1 - K] % MOD
            ssum[m + 1] = s
        ans = 0
        for i, v in enumerate(nums):
            ans = (ans + (v % MOD) * (ssum[n - 1 - i] + ssum[i])) % MOD
        return ans
