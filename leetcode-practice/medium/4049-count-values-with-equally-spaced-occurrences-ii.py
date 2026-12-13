# LeetCode 4049. Count Values With Equally Spaced Occurrences II — Medium
# https://leetcode.com/problems/count-values-with-equally-spaced-occurrences-ii/
# Submission 2209322651 — Accepted, Python3
#
# My thinking: a value is special when it appears at least three times
# and all its occurrence indices form an arithmetic progression. I
# collect the index list for every distinct value in one pass, then
# for each list with three or more entries I take the gap between the
# first two indices and check that every later gap is the same — if
# so, that value counts once.
class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        pos = {}
        for i, x in enumerate(nums):
            pos.setdefault(x, []).append(i)
        ans = 0
        for idx in pos.values():
            if len(idx) >= 3:
                d = idx[1] - idx[0]
                if all(idx[j] - idx[j - 1] == d for j in range(2, len(idx))):
                    ans += 1
        return ans
