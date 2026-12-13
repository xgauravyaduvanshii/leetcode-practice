# LeetCode 3644. Maximum K to Sort a Permutation — Medium
# https://leetcode.com/problems/maximum-k-to-sort-a-permutation/
# Submission 2208011637 — Accepted, Python3 (824/824)
#
# My thinking: a swap with value k is only allowed between two
# positions whose values AND to exactly k, so both values must
# contain every bit of k — k has to be a submask of both. Every
# misplaced element must move by such swaps, so k must be a
# submask of every misplaced element, and the largest value with
# that property is the bitwise AND of all the misplaced values.
# If the permutation is already sorted there is nothing to swap
# and the answer is 0. O(n) time, O(1) extra space.
class Solution:
    def sortPermutation(self, nums: List[int]) -> int:
        ans = None
        for i, v in enumerate(nums):
            if v != i:
                ans = v if ans is None else ans & v
        return ans if ans is not None else 0
