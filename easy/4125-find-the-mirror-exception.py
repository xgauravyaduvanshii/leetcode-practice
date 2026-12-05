# LeetCode 4125. Find the Mirror Exception — Easy
# https://leetcode.com/problems/find-the-mirror-exception/
# Submission 2209669426 — Accepted, Python3 (980/980 testcases)
#
# My thinking: I put every value in a set, then scan the array in
# order and return the first value whose digit-reversal is missing
# from the set. Reversing through a string keeps leading zeros out
# of the way, and if every reversal is present there is no mirror
# exception, so I return -1.
class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        present = set(nums)
        for value in nums:
            reversed_value = int(str(value)[::-1])
            if reversed_value not in present:
                return value
        return -1
