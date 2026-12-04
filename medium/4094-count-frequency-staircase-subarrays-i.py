# LeetCode 4094. Count Frequency Staircase Subarrays I — Medium
# https://leetcode.com/problems/count-frequency-staircase-subarrays-i/
# Submission 2209475234 — Accepted, Python3
#
# My thinking: for each left end I extend right, tracking each
# distinct value's first-appearance rank and its running frequency,
# plus a mismatch count of values whose frequency is not yet their
# rank. A new distinct value starts with frequency 1 against rank =
# its order; growing a frequency toward its rank fixes a mismatch,
# growing past it creates one, and growing past the rank can never be
# repaired by extending further, so I break. Whenever the mismatch
# count is 0, the subarray is a staircase.
class Solution:
    def countStaircase(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for left in range(n):
            freq = {}
            rank = {}
            mismatch = 0
            distinct = 0
            for right in range(left, n):
                v = nums[right]
                if v not in rank:
                    distinct += 1
                    rank[v] = distinct
                    freq[v] = 1
                    if distinct != 1:
                        mismatch += 1
                else:
                    rk = rank[v]
                    f = freq[v]
                    if f == rk:
                        mismatch += 1
                    elif f + 1 == rk:
                        mismatch -= 1
                    freq[v] = f + 1
                    if freq[v] > rk:
                        break
                if mismatch == 0:
                    ans += 1
        return ans
