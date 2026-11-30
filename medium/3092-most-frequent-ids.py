# LeetCode 3092. Most Frequent IDs — Medium
# https://leetcode.com/problems/most-frequent-ids/
# Submission 2206574573 — Accepted, Python3
#
# My thinking: keep a running count per id and a max-heap of
# (-count, id). After each update push the id's new count; the
# heap top may be stale (an older, larger count for the same id),
# so pop tops whose stored count no longer matches the live count.
# The top that survives is the current maximum frequency — an
# empty heap means every count is zero.

import heapq
from typing import List


class Solution:
    def mostFrequentIDs(self, nums: List[int], freq: List[int]) -> List[int]:
        cnt = {}
        heap = []
        ans = []
        for num, f in zip(nums, freq):
            cnt[num] = cnt.get(num, 0) + f
            heapq.heappush(heap, (-cnt[num], num))
            while heap and -heap[0][0] != cnt.get(heap[0][1], 0):
                heapq.heappop(heap)
            ans.append(-heap[0][0] if heap else 0)
        return ans
