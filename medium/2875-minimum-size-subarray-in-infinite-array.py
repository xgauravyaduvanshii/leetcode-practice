# LeetCode 2875. Minimum Size Subarray in Infinite Array — Medium
# https://leetcode.com/problems/minimum-size-subarray-in-infinite-array/
# Submission 2205966294 — Accepted, Python3
#
# My thinking: the numbers are all positive, so a shortest
# subarray either sits inside a single copy — a sliding window
# finds it — or it wraps around: a suffix of one copy, some whole
# copies, then a prefix of the next. For each suffix, the prefix
# sum I need is fixed modulo the copy total, so I look it up in a
# table of prefix sums and fill the rest with whole copies.
from typing import List


class Solution:
    def minSizeSubarray(self, nums: List[int], target: int) -> int:
        n = len(nums)
        total = sum(nums)
        ans = float('inf')
        left = 0
        cur = 0
        for right, x in enumerate(nums):
            cur += x
            while cur > target and left <= right:
                cur -= nums[left]
                left += 1
            if cur == target:
                ans = min(ans, right - left + 1)
        pref = {0: 0}
        s = 0
        for j, x in enumerate(nums, 1):
            s += x
            pref[s] = j
        suf = 0
        for i in range(n, -1, -1):
            ls = n - i
            r = (target - suf) % total
            for p in (r, r + total):
                if p in pref:
                    rem = target - suf - p
                    if rem >= 0 and rem % total == 0:
                        ans = min(ans, ls + pref[p] + (rem // total) * n)
            if i > 0:
                suf += nums[i - 1]
        return -1 if ans == float('inf') else ans
