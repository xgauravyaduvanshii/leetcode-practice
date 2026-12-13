# LeetCode 3397. Maximum Number of Distinct Elements After Operations — Medium
# https://leetcode.com/problems/maximum-number-of-distinct-elements-after-operations/
# Submission 2207295044 — Accepted, Python3
#
# My thinking: I sort the numbers and hand out the smallest free value I
# can to each one in turn. For x I can use anything from x-k to x+k, and
# to leave room for the later (larger) numbers I take the smallest value
# in that range that is not already taken — max(x-k, previous+1). If that
# is still within x+k I take it and count one more distinct value;
# otherwise x has to collide with an earlier value. Taking the smallest
# free value can never hurt: any solution can be shifted to use it without
# losing a distinct value.

from typing import List


class Solution:
    def maxDistinctElements(self, nums: List[int], k: int) -> int:
        nums.sort()
        count = 0
        prev = None  # last value used, None before the first element
        for x in nums:
            cand = x - k if prev is None else max(x - k, prev + 1)
            if cand <= x + k:
                count += 1
                prev = cand
        return count
