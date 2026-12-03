# LeetCode 3904. Smallest Stable Index II — Medium
# https://leetcode.com/problems/smallest-stable-index-ii/
# Submission 2208888240 — Accepted, Python3 (928/928 testcases)
#
# My thinking: the instability score at index i is the largest value
# seen so far minus the smallest value still to come, so I walk the
# array once from the right to record the suffix minimum at every
# position, then walk it once from the left keeping the prefix
# maximum. The first index where prefix maximum minus suffix minimum
# is at most k is the smallest stable index, and if no index
# qualifies the answer is -1. Two linear passes, O(n) time.
class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n = len(nums)
        suff_min = [0] * n
        cur = nums[-1]
        for i in range(n - 1, -1, -1):
            cur = min(cur, nums[i])
            suff_min[i] = cur
        pref_max = nums[0]
        for i, x in enumerate(nums):
            pref_max = max(pref_max, x)
            if pref_max - suff_min[i] <= k:
                return i
        return -1
