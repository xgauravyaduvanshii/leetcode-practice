# LeetCode 2786. Visit Array Positions to Maximize Score — Medium
# https://leetcode.com/problems/visit-array-positions-to-maximize-score/
# Submission 2205281691 — Accepted, Python3
#
# My thinking: the walk must start at position 0, so track
# the best score of a walk ending in an even value and one
# ending in an odd value, both seeded from nums[0]. For each
# next number, extend the best walk of the same parity for
# free, or the best walk of the opposite parity paying x.
# All values are positive, so extending is always worthwhile.
class Solution:
    def maxScore(self, nums: list[int], x: int) -> int:
        NEG = -10 ** 18
        best_even = nums[0] if nums[0] % 2 == 0 else NEG
        best_odd = nums[0] if nums[0] % 2 == 1 else NEG
        for v in nums[1:]:
            if v % 2 == 0:
                best_even = v + max(best_even, best_odd - x)
            else:
                best_odd = v + max(best_odd, best_even - x)
        return max(best_even, best_odd)
