# LeetCode 4072. Maximum Alternating Subarray Sum With One Deletion — Medium
# https://leetcode.com/problems/maximum-alternating-subarray-sum-with-one-deletion/
# Submission 2209443337 — Accepted, Python3
#
# My thinking: four states track the best alternating sum of a
# subarray ending at the current element: a/b end with a +/-
# term and use no deletion, c/d the same with the one deletion used.
# Starting fresh gives x for a and c; extending flips the sign (b
# from a, d from c); deleting the current element carries a into c
# and b into d unchanged. The answer is the best of the four states
# over all positions.
class Solution:
    def maxAlternatingSum(self, nums: list[int]) -> int:
        NEG = float('-inf')
        a = b = c = d = NEG
        ans = NEG
        for x in nums:
            na = max(x, b + x)
            nb = a - x if a != NEG else NEG
            nc = max(x, d + x if d != NEG else NEG, a)
            nd = max(b, c - x if c != NEG else NEG)
            a, b, c, d = na, nb, nc, nd
            ans = max(ans, a, b, c, d)
        return int(ans)
