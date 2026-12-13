# LeetCode 3974. Maximum Total Sum of K Selected Elements — Medium
# https://leetcode.com/problems/maximum-total-sum-of-k-selected-elements/
# Submission 2209114883 — Accepted, Python3
#
# My thinking: I pick k elements and multiply the picked ones by mul,
# mul - 1, mul - 2, ... in some order, then add the rest unmultiplied.
# The multipliers are largest first, so sorting the numbers largest
# first and pairing them in order is best by the rearrangement idea:
# the biggest number should get the biggest multiplier. Only mul - 1
# multipliers are above 1, so at most the first min(k, mul - 1) picks
# are multiplied, and every later pick just adds its plain value.
class Solution:
    def maxSum(self, nums: list[int], k: int, mul: int) -> int:
        nums.sort(reverse=True)
        m = min(k, mul - 1)
        ans = 0
        for i in range(m):
            ans += nums[i] * (mul - i)
        for i in range(m, k):
            ans += nums[i]
        return ans
