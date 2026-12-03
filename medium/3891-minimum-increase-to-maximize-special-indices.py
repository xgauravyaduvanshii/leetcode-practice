# LeetCode 3891. Minimum Increase to Maximize Special Indices — Medium
# https://leetcode.com/problems/minimum-increase-to-maximize-special-indices/
# Submission 2208875544 — Accepted, Python3 (1027/1027 testcases)
#
# My thinking: an index can only be special if it ends up strictly
# above both of its neighbours, and I can only raise numbers, never
# lower them. So making index i special costs exactly
# max(0, max(nums[i-1], nums[i+1]) + 1 - nums[i]) — raising a neighbour
# can never make this cheaper, and raising i itself never helps any
# other index, because special indices cannot sit next to each other
# and i's only neighbours are i-1 and i+1. That turns the whole problem
# into picking a set of non-adjacent indices: I walk the candidate
# indices from left to right keeping the best result so far, and at
# each index I compare skipping it with taking it (which adds one
# special index and its cost on top of the best result up to two
# places back). When two choices give the same count of special
# indices I keep the cheaper one, so the walk ends with the maximum
# count at the minimum total cost.
class Solution:
    def minIncrease(self, nums: list[int]) -> int:
        # best up to the previous index, and up to the one before it:
        # each is a (special count, total cost) pair.
        best_prev = (0, 0)
        best_so_far = (0, 0)
        for i in range(1, len(nums) - 1):
            cost = max(0, max(nums[i - 1], nums[i + 1]) + 1 - nums[i])
            take = (best_prev[0] + 1, best_prev[1] + cost)
            if take[0] > best_so_far[0] or (
                take[0] == best_so_far[0] and take[1] < best_so_far[1]
            ):
                new_best = take
            else:
                new_best = best_so_far
            best_prev, best_so_far = best_so_far, new_best
        return best_so_far[1]
