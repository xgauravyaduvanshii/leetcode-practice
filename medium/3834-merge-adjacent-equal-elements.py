# LeetCode 3834. Merge Adjacent Equal Elements — Medium
# https://leetcode.com/problems/merge-adjacent-equal-elements/
# Submission 2208592175 — Accepted, Python3 (1113/1113)
#
# My thinking: merging the leftmost equal adjacent pair first is
# the same as scanning left to right with a stack — when the new
# value equals the stack top, the two merge into their sum, and the
# sum may in turn equal the new top, so I keep merging while the top
# matches. Each element is pushed and popped at most once, so the
# whole pass is linear and the stack at the end is exactly the array
# after all possible merges.
from typing import List

class Solution:
    def mergeAdjacent(self, nums: List[int]) -> List[int]:
        stack = []
        for x in nums:
            while stack and stack[-1] == x:
                x += stack.pop()
            stack.append(x)
        return stack
