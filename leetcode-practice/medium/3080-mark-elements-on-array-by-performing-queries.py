# LeetCode 3080. Mark Elements on Array by Performing Queries — Medium
# https://leetcode.com/problems/mark-elements-on-array-by-performing-queries/
# Submission 2206417512 — Accepted, Python3
#
# My thinking: the "smallest unmarked" order never changes, so I
# sort the indices once by (value, index) and walk that order with
# a pointer. Each query marks its own index if still unmarked, then
# marks up to k more from the pointer — skipping ones already
# marked without spending k — and I keep a running sum of the
# unmarked values, so every query answers in the time it actually
# marks.

from typing import List


class Solution:
    def unmarkedSumArray(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums)
        order = sorted(range(n), key=lambda i: (nums[i], i))
        marked = [False] * n
        total = sum(nums)
        p = 0
        ans = []
        for idx, k in queries:
            if not marked[idx]:
                marked[idx] = True
                total -= nums[idx]
            while k > 0 and p < n:
                j = order[p]
                p += 1
                if marked[j]:
                    continue
                marked[j] = True
                total -= nums[j]
                k -= 1
            ans.append(total)
        return ans
