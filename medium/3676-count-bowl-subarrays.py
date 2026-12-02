# LeetCode 3676. Count Bowl Subarrays — Medium
# https://leetcode.com/problems/count-bowl-subarrays/
# Submission 2208080954 — Accepted, Python3 (1002/1002)
#
# My thinking: a subarray is a bowl when both ends are
# strictly greater than everything between them, so for a
# fixed right end r the left end l must be the nearest index
# to the left that is greater than nums[r] (or any index
# farther left whose value is greater than nums[r] but with
# nothing in between reaching up to it). Scanning left to
# right with a strictly decreasing stack of indices keeps
# exactly the candidates: when nums[r] arrives, every
# smaller element on the stack is popped — each popped index
# l forms a bowl with r whenever the gap is at least 2
# (length at least 3), because everything between l and r is
# smaller than both ends. After popping, the remaining stack
# top (if any) is the first element to the left that is
# greater than nums[r], and it also forms a bowl with r
# whenever the gap is at least 2. Each bowl is counted
# exactly once, at its right endpoint, and the total can be
# large so it is accumulated in a 64-bit integer. O(n) time,
# O(n) extra space.
class Solution:
    def bowlSubarrays(self, nums: List[int]) -> int:
        stack = []
        count = 0
        for r, value in enumerate(nums):
            while stack and nums[stack[-1]] < value:
                left = stack.pop()
                if r - left >= 2:
                    count += 1
            if stack and r - stack[-1] >= 2:
                count += 1
            stack.append(r)
        return count
