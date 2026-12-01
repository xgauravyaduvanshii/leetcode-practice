# LeetCode 3346. Maximum Frequency of an Element After Performing Operations I — Medium
# https://leetcode.com/problems/maximum-frequency-of-an-element-after-performing-operations-i/
# Submission 2207130039 — Accepted, Python3
#
# My thinking:
# After sorting, I pick a target value t and ask which elements can be
# turned into t: exactly those inside [t - k, t + k]. Elements already
# equal to t cost nothing, every other element in the window costs one
# operation, and I have numOperations of those to spend — so t can reach
# a frequency of (already equal) + min(numOperations, in-window but not
# equal). The window count only changes when t - k or t + k passes an
# element, and the already-equal count only changes at an element, so
# the best target is always one of nums[i], nums[i] - k or nums[i] + k.
# I check all of those with binary search, which is O(n log n).

from bisect import bisect_left, bisect_right
from typing import List


class Solution:
    def maxFrequency(self, nums: List[int], k: int, numOperations: int) -> int:
        nums.sort()
        candidates = set(nums)
        for x in nums:
            candidates.add(x - k)
            candidates.add(x + k)
        ans = 0
        for t in candidates:
            lo = bisect_left(nums, t - k)
            hi = bisect_right(nums, t + k)
            equal = bisect_right(nums, t) - bisect_left(nums, t)
            ans = max(ans, equal + min(numOperations, (hi - lo) - equal))
        return ans
