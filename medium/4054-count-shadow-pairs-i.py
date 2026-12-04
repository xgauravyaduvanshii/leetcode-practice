# LeetCode 4054. Count Shadow Pairs I — Medium
# https://leetcode.com/problems/count-shadow-pairs-i/
# Submission 2209359817 — Accepted, Python3
#
# My thinking: for a pair (i, j) with nums[i] < nums[j] to be a shadow
# pair, no value strictly between nums[i] and nums[j] may appear
# between them — in particular, once a smaller value has appeared, any
# later larger value still pairs with it, but a value that is smaller
# than everything after it blocks the larger values before it. I keep
# a strictly increasing stack of distinct values with their counts,
# plus `total`, the number of elements in the stack. For each x I pop
# every stack value greater than x (they can never be the left end of
# a future pair, since x is smaller and sits between them and anything
# later). If x equals the stack top, it pairs with every smaller
# element in the stack (total minus that value's own count); otherwise
# it pairs with every element in the stack. Then x joins the stack.
class Solution:
    def shadowPairs(self, nums: list[int]) -> int:
        stack = []
        total = 0
        ans = 0
        for x in nums:
            while stack and stack[-1][0] > x:
                total -= stack[-1][1]
                stack.pop()
            if stack and stack[-1][0] == x:
                ans += total - stack[-1][1]
                stack[-1][1] += 1
                total += 1
            else:
                ans += total
                stack.append([x, 1])
                total += 1
        return ans
