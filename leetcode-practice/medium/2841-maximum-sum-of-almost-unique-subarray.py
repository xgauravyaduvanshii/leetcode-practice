# LeetCode 2841. Maximum Sum of Almost Unique Subarray — Medium
# https://leetcode.com/problems/maximum-sum-of-almost-unique-subarray/
# Submission 2205350727 — Accepted, Python3
#
# My thinking: slide a window of fixed length k across the
# array, keeping the running sum and a count of how many
# distinct values the window holds. Whenever the window has
# at least m distinct values, its sum is a candidate for
# the answer; if no window qualifies, the answer is 0.
from collections import Counter


class Solution:
    def maxSum(self, nums: list[int], m: int, k: int) -> int:
        counts = Counter(nums[:k])
        total = sum(nums[:k])
        ans = total if len(counts) >= m else 0
        for i in range(k, len(nums)):
            out, inn = nums[i - k], nums[i]
            counts[out] -= 1
            if counts[out] == 0:
                del counts[out]
            counts[inn] += 1
            total += inn - out
            if len(counts) >= m:
                ans = max(ans, total)
        return ans
