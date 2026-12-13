# LeetCode 2934. Minimum Operations to Maximize Last Elements in Arrays — Medium
# https://leetcode.com/problems/minimum-operations-to-maximize-last-elements-in-arrays/
# Submission 2206040697 — Accepted, Python3
#
# My thinking: the goal is for each array's last element to be its
# maximum. The last pair can stay as it is or be swapped once, and
# then every earlier pair is forced: if it already fits under the
# two lasts, leave it; if only the swapped way fits, swap it; if
# neither fits, that choice of lasts is impossible. I try both
# choices for the last pair and keep the cheaper working one.
from typing import List


class Solution:
    def minOperations(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1)
        INF = float('inf')

        def check(last1, last2, base):
            ops = base
            for i in range(n - 1):
                x, y = nums1[i], nums2[i]
                if x <= last1 and y <= last2:
                    continue
                if y <= last1 and x <= last2:
                    ops += 1
                else:
                    return INF
            return ops

        ans = min(
            check(nums1[n - 1], nums2[n - 1], 0),
            check(nums2[n - 1], nums1[n - 1], 1),
        )
        return -1 if ans == INF else ans
