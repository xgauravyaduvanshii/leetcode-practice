# LeetCode 3097. Shortest Subarray With OR at Least K II — Medium
# https://leetcode.com/problems/shortest-subarray-with-or-at-least-k-ii/
# Submission 2206624580 — Accepted, Python3
#
# My thinking: sliding window with a per-bit count over the 32
# bits. Adding a number sets the bits it has (the window OR is the
# union of the counts), removing one clears a bit only when its
# count drops to zero. While the window OR is >= k, shrink from
# the left and keep the shortest length seen — every shorter window
# ending at the same right end is contained in a longer one with
# the same or smaller OR, so the minimum is found this way.

from typing import List


class Solution:
    def minimumSubarrayLength(self, nums: List[int], k: int) -> int:
        cnt = [0] * 32
        cur = 0
        ans = 10**18
        left = 0
        for right, x in enumerate(nums):
            v = x
            while v:
                low = v & -v
                b = low.bit_length() - 1
                cnt[b] += 1
                cur |= low
                v ^= low
            while cur >= k and left <= right:
                ans = min(ans, right - left + 1)
                v = nums[left]
                while v:
                    low = v & -v
                    b = low.bit_length() - 1
                    cnt[b] -= 1
                    if cnt[b] == 0:
                        cur &= ~low
                    v ^= low
                left += 1
        return ans if ans < 10**18 else -1
