# LeetCode 3795. Minimum Subarray Length With Distinct Sum At Least K — Medium
# https://leetcode.com/problems/minimum-subarray-length-with-distinct-sum-at-least-k/
# Submission 2208550093 — Accepted, Python3 (1031/1031)
#
# My thinking: the distinct sum of a window only grows when a value
# appears for the first time, so I slide a window and keep a count of
# each value. Whenever the distinct sum reaches k, I shrink the window
# from the left as far as possible while it still reaches k, recording
# the shortest length seen. Each value's contribution is added once
# when its count goes 0 -> 1 and removed once when it goes 1 -> 0.
from typing import List


class Solution:
    def minLength(self, nums: List[int], k: int) -> int:
        from collections import Counter
        cnt = Counter()
        distinct = 0
        ans = len(nums) + 1
        left = 0
        for right, x in enumerate(nums):
            if cnt[x] == 0:
                distinct += x
            cnt[x] += 1
            while distinct >= k:
                ans = min(ans, right - left + 1)
                y = nums[left]
                cnt[y] -= 1
                if cnt[y] == 0:
                    distinct -= y
                left += 1
        return ans if ans <= len(nums) else -1
