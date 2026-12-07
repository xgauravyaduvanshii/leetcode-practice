# LeetCode 2968. Apply Operations to Maximize Frequency Score — Hard
# https://leetcode.com/problems/apply-operations-to-maximize-frequency-score/
# Submission 2211390033 — Accepted, Python3
#
# My thinking: after sorting, the cheapest way to make a
# window equal is to move everything to its median, and a
# prefix sum gives that cost in O(1). I slide a window and
# shrink its left end while the median cost is over k.

from typing import List


class Solution:
    def maxFrequencyScore(self, nums: List[int], k: int) -> int:
        nums.sort()
        n = len(nums)
        prefix = [0] * (n + 1)
        for i, x in enumerate(nums):
            prefix[i + 1] = prefix[i] + x

        def cost(l, r):
            m = (l + r) // 2
            median = nums[m]
            left_cost = median * (m - l) - (prefix[m] - prefix[l])
            right_cost = (prefix[r + 1] - prefix[m + 1]) - median * (r - m)
            return left_cost + right_cost

        ans = 1
        left = 0
        for right in range(n):
            while cost(left, right) > k:
                left += 1
            ans = max(ans, right - left + 1)
        return ans
