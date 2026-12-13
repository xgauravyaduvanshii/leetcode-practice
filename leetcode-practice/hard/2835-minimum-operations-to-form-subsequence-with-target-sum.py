# LeetCode 2835. Minimum Operations to Form Subsequence With Target Sum — Hard
# https://leetcode.com/problems/minimum-operations-to-form-subsequence-with-target-sum/
# Submission 2211249798 — Accepted, Python3
#
# My thinking: I count how many of each power of two I
# hold, and give up at once when their total is below
# the target. Walking the bits of the target from low
# to high, when a needed bit is missing I split a larger
# power down to it, counting the splits as operations,
# and I carry pairs of equal powers upward.

from typing import List


class Solution:
    def minOperations(self, nums: List[int], target: int) -> int:
        from collections import Counter
        cnt = Counter(nums)
        if sum(nums) < target:
            return -1
        ans = 0
        for bit in range(31):
            need = (target >> bit) & 1
            have = cnt.get(1 << bit, 0)
            if need:
                if have > 0:
                    cnt[1 << bit] = have - 1
                else:
                    j = bit + 1
                    while cnt.get(1 << j, 0) == 0:
                        j += 1
                    ans += j - bit
                    cnt[1 << j] -= 1
                    for t in range(bit + 1, j):
                        cnt[1 << t] = cnt.get(1 << t, 0) + 1
            cnt[1 << (bit + 1)] = cnt.get(1 << (bit + 1), 0) + cnt[1 << bit] // 2
        return ans
