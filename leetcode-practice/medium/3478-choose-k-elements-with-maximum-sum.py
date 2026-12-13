# LeetCode 3478. Choose K Elements With Maximum Sum — Medium
# https://leetcode.com/problems/choose-k-elements-with-maximum-sum/
# Submission 2207455797 — Accepted, Python3

# My thinking: for index i only the indices with a smaller nums1 count,
# so I sort all indices by nums1 and sweep from smallest to largest,
# keeping the best nums2 values seen so far in a min-heap of at most k
# entries plus their running sum. Indices sharing the same nums1 value
# must not see each other, so I answer a whole equal-value group from
# the heap first and only then push the group's nums2 values into it.
# Each nums2 value enters and leaves the heap once, giving O(n log k).

import heapq
from typing import List


class Solution:
    def findMaxSum(self, nums1: List[int], nums2: List[int], k: int) -> List[int]:
        n = len(nums1)
        order = sorted(range(n), key=lambda i: nums1[i])
        ans = [0] * n
        heap = []  # min-heap of the chosen nums2 values (at most k)
        s = 0
        i = 0
        while i < n:
            j = i
            while j < n and nums1[order[j]] == nums1[order[i]]:
                j += 1
            # Answer the whole equal-nums1 group before adding its values.
            for t in range(i, j):
                ans[order[t]] = s
            for t in range(i, j):
                v = nums2[order[t]]
                if len(heap) < k:
                    heapq.heappush(heap, v)
                    s += v
                elif k > 0 and v > heap[0]:
                    s += v - heapq.heapreplace(heap, v)
            i = j
        return ans
