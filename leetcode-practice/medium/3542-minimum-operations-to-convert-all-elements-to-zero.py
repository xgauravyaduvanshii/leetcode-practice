# LeetCode 3542. Minimum Operations to Convert All Elements to Zero — Medium
# https://leetcode.com/problems/minimum-operations-to-convert-all-elements-to-zero/
# Submission 2207692937 — Accepted, Python3 (968/968)
#
# My thinking: one operation can only clear the minimum of the
# subarray it picks, and a subarray holding a zero can clear nothing
# at all (its minimum is zero), so zeros split the array into
# independent blocks. Inside a block I scan left to right keeping a
# stack of strictly increasing values I have already paid an
# operation for. A new value x pops every larger value off the stack
# — those operations are spent and cannot reach past x. If x is
# still on the stack, it is already covered by an earlier operation
# on a wider stretch; if not, x needs one fresh operation of its own
# and goes on the stack. Each value is pushed and popped at most
# once, so the whole scan is linear.
from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        stack = []
        ans = 0
        for x in nums:
            while stack and stack[-1] > x:
                stack.pop()
            if x == 0:
                continue
            if not stack or stack[-1] < x:
                stack.append(x)
                ans += 1
        return ans
