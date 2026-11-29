# LeetCode 2874. Maximum Value of an Ordered Triplet II — Medium
# https://leetcode.com/problems/maximum-value-of-an-ordered-triplet-ii/
# Submission 2205961151 — Accepted, Python3
#
# My thinking: for the middle index j, the best i before it is
# simply the largest nums[i] with i < j, and the best k after it
# is the largest nums[k] with k > j. So I precompute prefix
# maximums and suffix maximums once, try every j in the middle,
# and keep the largest (prefix_max[j-1] - nums[j]) * suffix_max[j+1]
# — floored at 0, since a triplet is never worth less than nothing.
from typing import List


class Solution:
    def maximumTripletValue(self, nums: List[int]) -> int:
        n = len(nums)
        prefix_max = [0] * n
        prefix_max[0] = nums[0]
        for i in range(1, n):
            prefix_max[i] = max(prefix_max[i - 1], nums[i])
        suffix_max = [0] * n
        suffix_max[n - 1] = nums[n - 1]
        for i in range(n - 2, -1, -1):
            suffix_max[i] = max(suffix_max[i + 1], nums[i])
        ans = 0
        for j in range(1, n - 1):
            ans = max(ans, (prefix_max[j - 1] - nums[j]) * suffix_max[j + 1])
        return ans
