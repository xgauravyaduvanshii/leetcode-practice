# LeetCode 3724. Minimum Operations to Transform Array — Medium
# https://leetcode.com/problems/minimum-operations-to-transform-array/
# Submission 2208201279 — Accepted, Python3 (1011/1011)
#
# My thinking: every position i except the appended one
# simply has to change from nums1[i] to nums2[i], costing
# |nums1[i] - nums2[i]|, and the append itself costs 1.
# For the appended index j, one value has to serve two
# targets: I first move nums1[j] to some value x (paying
# |nums1[j] - x|), append a copy of it, then move position
# j from x to nums2[j] and move the copy from x to
# nums2[n]. So the cost tied to j is |nums1[j] - x| +
# |x - nums2[j]| + |x - nums2[n]|, which is minimized by
# taking x as the median of the three values — the point
# that minimizes the sum of absolute distances to them.
# I take the minimum over all choices of j, replacing
# j's plain |nums1[j] - nums2[j]| term in the base cost
# with that median cost, plus the 1 append operation.
# O(n) time, O(1) extra space.
class Solution:
    def minOperations(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1)
        base = sum(abs(nums1[i] - nums2[i]) for i in range(n))
        best = None
        for j in range(n):
            a, b, c = nums1[j], nums2[j], nums2[n]
            median = sorted((a, b, c))[1]
            median_cost = abs(a - median) + abs(b - median) + abs(c - median)
            total = base - abs(a - b) + median_cost + 1
            if best is None or total < best:
                best = total
        return best
