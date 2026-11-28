# LeetCode 2789. Largest Element in an Array after Merge Operations — Medium
# https://leetcode.com/problems/largest-element-in-an-array-after-merge-operations/
# Submission 2205292386 — Accepted, Python3
#
# My thinking: merges can only flow to the right (an element
# merges into its right neighbour when it is no larger), so
# sweep from the right keeping the running merged sum. When
# the next element fits under the sum, it joins it; otherwise
# it starts a new, smaller group. The largest running sum seen
# is the answer.
class Solution:
    def maxArrayValue(self, nums: list[int]) -> int:
        cur = 0
        ans = 0
        for v in reversed(nums):
            cur = cur + v if v <= cur else v
            ans = max(ans, cur)
        return ans
