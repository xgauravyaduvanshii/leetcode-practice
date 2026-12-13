# LeetCode 3523. Make Array Non-decreasing — Medium
# https://leetcode.com/problems/make-array-non-decreasing/
# Submission 2207667426 — Accepted, Python3 (738/738)
#
# My thinking: scan from right to left, keeping a stack of the maximums
# of the segments already fixed on the right. The stack stays
# non-decreasing from left to right, which is exactly what the final
# array needs. A new value x can stand on its own only if it is at most
# the max of the segment to its right; if that max is smaller than x,
# the two would read as a decrease, so x has to swallow that segment
# (and any further ones smaller than x) into one merged segment whose
# max is x. Every value ends up either as its own segment or swallowed
# into a bigger one, and the segments left in the stack are the largest
# possible non-decreasing array.
class Solution:
    def maximumPossibleSize(self, nums: List[int]) -> int:
        stack = []
        for x in reversed(nums):
            while stack and stack[-1] < x:
                stack.pop()
            stack.append(x)
        return len(stack)
