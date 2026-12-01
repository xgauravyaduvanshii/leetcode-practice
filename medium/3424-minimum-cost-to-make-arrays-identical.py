# LeetCode 3424. Minimum Cost to Make Arrays Identical — Medium
# https://leetcode.com/problems/minimum-cost-to-make-arrays-identical/
# Submission 2207340806 — Accepted, Python3

# My thinking:
# There are only two sensible strategies. Either never rearrange and
# just fix each position in place, which costs sum |arr[i] - brr[i]|,
# or pay k once to rearrange freely and then match values in order.
# After a free rearrangement the cheapest pairing is sorted-to-sorted:
# pairing the smallest remaining arr value with the smallest remaining
# brr value never hurts (the rearrangement inequality for absolute
# differences), so that cost is k + sum |sorted(arr)[i] -
# sorted(brr)[i]|. The answer is the cheaper of the two strategies.

from typing import List


class Solution:
    def minCost(self, arr: List[int], brr: List[int], k: int) -> int:
        direct = sum(abs(a - b) for a, b in zip(arr, brr))
        rearranged = k + sum(abs(a - b) for a, b in zip(sorted(arr), sorted(brr)))
        return min(direct, rearranged)
