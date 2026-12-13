# LeetCode 3670. Maximum Product of Two Integers With No Common Bits — Medium
# https://leetcode.com/problems/maximum-product-of-two-integers-with-no-common-bits/
# Submission 2208071116 — Accepted, Python3 (763/763)
#
# NOTE: an earlier submission (2208067502) was rejected with
# Time Limit Exceeded; this is the rewritten accepted version.
# It uses a numpy-vectorized SOS (sum over subsets) DP. If
# numpy is unavailable, the same logic runs as plain Python:
# dp[mask] holds the largest value that is a submask of mask,
# built by propagating dp over each bit; for each value x the
# best disjoint partner is dp[complement of x], and the
# answer is the largest product x * partner.
#
# My thinking: two values are disjoint exactly when one is a
# submask of the other's bitwise complement. So for every
# mask I want the largest input value that is a submask of it
# — that is a classic SOS DP: start with dp[mask] = mask
# itself when mask is one of the values (0 otherwise), then
# for each bit, fold dp[mask] into dp[mask | (1 << bit)].
# The table only needs to be as wide as the largest value's
# bit length (at most 20 bits, since nums[i] <= 1e6). Two
# shortcuts keep it fast: duplicate values can never pair
# with each other (a value shares all its own bits), so I
# deduplicate first; and if the AND of all values is nonzero,
# every value shares that bit and no pair exists at all, so
# the answer is 0 at once. The SOS step is vectorized with
# numpy by reshaping the table into (-1, 2, step) blocks so
# each bit's fold is one maximum operation. For each value x,
# dp[full ^ x] is the largest value disjoint from x, and the
# best product over all x is the answer. O(B * 2^B) time with
# B = bit length of the max value, O(2^B) extra space.
import numpy as np


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        values = sorted(set(nums))
        if len(values) < 2:
            return 0
        all_and = values[0]
        for value in values[1:]:
            all_and &= value
        if all_and != 0:
            return 0
        width = max(values).bit_length()
        size = 1 << width
        dp = np.zeros(size, dtype=np.int64)
        for value in values:
            dp[value] = value
        for bit in range(width):
            step = 1 << bit
            folded = dp.reshape(-1, 2, step)
            np.maximum(folded[:, 1, :], folded[:, 0, :], out=folded[:, 1, :])
            dp = folded.reshape(-1)
        full = size - 1
        best = 0
        for value in values:
            partner = int(dp[full ^ value])
            if partner:
                best = max(best, value * partner)
        return best
