# LeetCode 2856. Minimum Array Length After Pair Removals — Medium
# https://leetcode.com/problems/minimum-array-length-after-pair-removals/
# Submission 2205450255 — Accepted, Python3
#
# My thinking: the array is sorted, so a pair always removes a
# smaller element together with a larger one after it. If I can
# remove k pairs, the k smallest elements must each be smaller
# than the k largest elements they pair with — that check is both
# necessary and enough, because pairing them in order never hurts.
# Whether k pairs are removable only gets harder as k grows, so I
# binary-search the largest removable k and the answer is n - 2k.
from typing import List


class Solution:
    def minLengthAfterRemovals(self, nums: List[int]) -> int:
        n = len(nums)
        lo, hi = 0, n // 2
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if all(nums[i] < nums[n - mid + i] for i in range(mid)):
                lo = mid
            else:
                hi = mid - 1
        return n - 2 * lo
