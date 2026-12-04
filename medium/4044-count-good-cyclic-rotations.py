# LeetCode 4044. Count Good Cyclic Rotations — Medium
# https://leetcode.com/problems/count-good-cyclic-rotations/
# Submission 2209317355 — Accepted, Python3
#
# My thinking: a rotation is good when the sum of its first half
# is strictly greater than the sum of its second half, which is
# the same as the first-half sum being more than half of the total.
# I slide a window of length n // 2 over the array: start with the
# sum of the first half, then for each rotation drop the element
# leaving the window and add the element entering it (wrapping
# around with modulo), and count the rotations where twice the
# window sum beats the total.
class Solution:
    def countGoodRotations(self, nums: list[int]) -> int:
        n = len(nums)
        h = n // 2
        total = sum(nums)
        first = sum(nums[:h])
        cnt = 0
        for i in range(n):
            if first * 2 > total:
                cnt += 1
            first -= nums[i]
            first += nums[(i + h) % n]
        return cnt
