# LeetCode 4103. Remove Elements by Type and Color — Medium
# https://leetcode.com/problems/remove-elements-by-type-and-color/
# Submission 2209487054 — Accepted, Python3
#
# My thinking: I scan the elements left to right, keeping a stack of
# runs (type, color, count) of consecutive equal elements. When a
# run's count reaches groupSize for its type, the whole group is
# removable, so I pop it — later elements then merge with the run
# underneath, exactly as removals would bring them together. If the
# stack is empty at the end, everything can be removed.
class Solution:
    def canRemoveAll(self, types: List[int], colors: List[int], groupSize: List[int]) -> bool:
        stack = []
        for t, c in zip(types, colors):
            if stack and stack[-1][0] == t and stack[-1][1] == c:
                stack[-1][2] += 1
            else:
                stack.append([t, c, 1])
            if stack[-1][2] == groupSize[t]:
                stack.pop()
        return not stack
