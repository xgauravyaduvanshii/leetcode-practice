# LeetCode 4014. Minimum Total Price After Applying Discounts — Medium
# https://leetcode.com/problems/minimum-total-price-after-applying-discounts/
# Submission 2209261431 — Accepted, Python3
#
# My thinking: the saving from pairing a price p with a discount d
# is p * d / 100, so the biggest saving comes from pairing the
# biggest discount with the biggest price (rearrangement: pairing
# the two sorted lists in the same order is optimal). Sort both
# descending, pair them off, and subtract the total saving from the
# sum of all prices. Extra discounts or prices beyond the shorter
# list simply go unused / undiscounted.
class Solution:
    def minPrice(self, prices: list[int], discounts: list[int]) -> float:
        prices.sort(reverse=True)
        discounts.sort(reverse=True)
        return sum(prices) - sum(p * d / 100 for p, d in zip(prices, discounts))
