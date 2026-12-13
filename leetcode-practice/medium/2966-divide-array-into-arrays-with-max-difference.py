# LeetCode 2966. Divide Array Into Arrays With Max Difference — Medium
# https://leetcode.com/problems/divide-array-into-arrays-with-max-difference/
# Submission 2206232951 — Accepted, Python3
#
# My thinking: sorting puts numbers that belong together next to
# each other, so I sort once and then cut the array into consecutive
# triples. Inside a triple the smallest and largest are the ends,
# so the triple is valid exactly when last minus first is at most k;
# if any triple fails, no grouping can work and I return empty.

from typing import List


class Solution:
    def divideArray(self, nums: List[int], k: int) -> List[List[int]]:
        nums.sort()
        ans = []
        for i in range(0, len(nums), 3):
            if nums[i + 2] - nums[i] > k:
                return []
            ans.append(nums[i:i + 3])
        return ans
