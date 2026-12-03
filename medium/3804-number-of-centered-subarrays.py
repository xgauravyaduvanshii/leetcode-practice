# LeetCode 3804. Number of Centered Subarrays — Medium
# https://leetcode.com/problems/number-of-centered-subarrays/
# Submission 2208560803 — Accepted, Python3 (1042/1042)
#
# My thinking: a subarray is centered when its sum equals one of its
# own elements. I try every start position and grow the subarray one
# element at a time, keeping a running total and the set of values seen
# so far. After adding each new element I just check whether the total
# is in that set — if it is, this subarray counts. Single elements
# always count, since a lone element equals its own sum.
class Solution:
    def centeredSubarrays(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            total = 0
            seen = set()
            for j in range(i, n):
                total += nums[j]
                seen.add(nums[j])
                if total in seen:
                    ans += 1
        return ans
