# LeetCode 3927. Minimize Array Sum Using Divisible Replacements — Medium
# https://leetcode.com/problems/minimize-array-sum-using-divisible-replacements/
# Submission 2208907003 — Accepted, Python3 (1002/1002 testcases)
#
# My thinking: replacing an element by one of its divisors can be
# repeated, so every element can shrink all the way down to the
# smallest value in the array that divides it — a smaller divisor
# is always at least as good, and nothing smaller than that
# smallest divisor can ever divide the element. I sort the distinct
# values ascending and, for each one in turn, hand it to every
# multiple of it that has not been claimed yet; because I go in
# ascending order, the first divisor to claim a value is its
# smallest divisor. Adding up each element's smallest divisor
# gives the minimum possible sum. The sieve touches each value
# once per divisor, about max(nums) * log(max(nums)) steps.
class Solution:
    def minArraySum(self, nums: list[int]) -> int:
        present = set(nums)
        top = max(nums)
        smallest: dict[int, int] = {}
        for d in sorted(present):
            for multiple in range(d, top + 1, d):
                if multiple in present and multiple not in smallest:
                    smallest[multiple] = d
        return sum(smallest[v] for v in nums)
