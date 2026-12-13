# LeetCode 3659. Partition Array Into K-Distinct Groups — Medium
# https://leetcode.com/problems/partition-array-into-k-distinct-groups/
# Submission 2208045740 — Accepted, Python3 (953/953)
#
# My thinking: there must be exactly n/k groups of size k, so
# if n is not divisible by k the answer is false at once. Each
# group holds distinct elements, so any single value can appear
# at most once per group — at most n/k times overall. That
# frequency bound is also sufficient: with g = n/k groups, put
# the copies of each value into distinct groups round-robin
# (value v's copies go to groups 0, 1, ..., freq(v) - 1, and
# different values interleave without clashing because no value
# exceeds g copies), which fills every group with k distinct
# elements. So I count frequencies and return false if any
# value appears more than n/k times, true otherwise.
# O(n) time, O(n) extra space for the counts.
from collections import Counter


class Solution:
    def partitionArray(self, nums: List[int], k: int) -> bool:
        n = len(nums)
        if n % k != 0:
            return False
        groups = n // k
        for count in Counter(nums).values():
            if count > groups:
                return False
        return True
