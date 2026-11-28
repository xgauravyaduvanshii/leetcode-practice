# LeetCode 2771. Longest Non-decreasing Subarray From Two Arrays — Medium
# https://leetcode.com/problems/longest-non-decreasing-subarray-from-two-arrays/
# Submission 2205263211 — Accepted, Python3
#
# My thinking: keep two running lengths — the longest
# non-decreasing subarray ending at i that takes nums1[i],
# and the same for nums2[i]. Each extends from whichever
# previous choice is no larger than it (or starts fresh at
# 1). The answer is the largest length seen anywhere.
class Solution:
    def maxNonDecreasingLength(self, nums1: list[int], nums2: list[int]) -> int:
        n = len(nums1)
        a = b = 1
        ans = 1
        for i in range(1, n):
            na = nb = 1
            if nums1[i - 1] <= nums1[i]:
                na = max(na, a + 1)
            if nums2[i - 1] <= nums1[i]:
                na = max(na, b + 1)
            if nums1[i - 1] <= nums2[i]:
                nb = max(nb, a + 1)
            if nums2[i - 1] <= nums2[i]:
                nb = max(nb, b + 1)
            a, b = na, nb
            ans = max(ans, a, b)
        return ans
