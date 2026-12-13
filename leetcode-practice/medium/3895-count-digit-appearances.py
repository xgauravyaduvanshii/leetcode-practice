# LeetCode 3895. Count Digit Appearances — Medium
# https://leetcode.com/problems/count-digit-appearances/
# Submission 2208877771 — Accepted, Python3 (751/751 testcases)
#
# My thinking: the question only asks how many times one digit shows
# up across the decimal spellings of all the numbers, so there is
# nothing to compute cleverly — I turn each number into its decimal
# string, count how many times the digit's character appears in it,
# and add those counts up. A number like 22 contributes two, a number
# that never contains the digit contributes zero.
class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        target = str(digit)
        return sum(str(x).count(target) for x in nums)
