# LeetCode 3824. Minimum K to Reduce Array Within Limit — Medium
# https://leetcode.com/problems/minimum-k-to-reduce-array-within-limit/
# Submission 2208583255 — Accepted, Python3 (1004/1004)
#
# My thinking: for a fixed k, reducing x to non-positive takes
# ceil(x / k) operations, so the total cost is the sum of those
# ceilings over all elements. That cost shrinks as k grows, so the
# predicate "total cost <= k^2" is monotone in k and I can binary
# search the smallest k that satisfies it. The answer is at most
# max(nums) (k = max(nums) costs at most n <= k^2 for the given
# bounds, and 317 covers the small-k edge), so the search range is
# [1, max(max(nums), 317)].
from typing import List

class Solution:
    def minimumK(self, nums: List[int]) -> int:
        def ok(k):
            return sum((x + k - 1) // k for x in nums) <= k * k

        lo, hi = 1, max(max(nums), 317)
        while lo < hi:
            mid = (lo + hi) // 2
            if ok(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
