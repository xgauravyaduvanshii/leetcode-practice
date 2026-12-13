# LeetCode 3876. Construct Uniform Parity Array II — Medium
# https://leetcode.com/problems/construct-uniform-parity-array-ii/
# Submission 2208850888 — Accepted, Python3 (1019/1019)
#
# My thinking: each position can stay as it is, or subtract another
# element from it (the result must stay at least 1). Subtracting an odd
# number flips the parity; subtracting an even number keeps it.
# Making everything even is only possible when there are no odd numbers
# at all: the smallest odd can never become even, because turning it
# even needs subtracting a smaller odd, and none exists, while
# subtracting an even leaves it odd. Making everything odd works exactly
# when the smallest odd is below every even number: each even subtracts
# that smallest odd and becomes odd, while the odds just stay as they
# are. That condition is the same as saying the smallest number overall
# is odd. So the answer is true when the minimum is odd, or when the
# whole array is already even.
from typing import List


class Solution:
    def uniformArray(self, nums1: list[int]) -> bool:
        smallest = min(nums1)
        all_even = all(map(lambda x: x % 2 == 0, nums1))
        return smallest % 2 == 1 or all_even
