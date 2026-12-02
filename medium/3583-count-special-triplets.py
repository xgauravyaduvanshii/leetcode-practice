# LeetCode 3583. Count Special Triplets — Medium
# https://leetcode.com/problems/count-special-triplets/
# Submission 2207837767 — Accepted, Python3 (1121/1121)
#
# My thinking: a special triplet is (i, j, k) with i < j < k and
# nums[i] == nums[k] == 2 * nums[j], so for each middle element x
# I need the number of 2x's before it times the number of 2x's
# after it. One scan keeps a frequency count of the elements seen
# so far (left) and of the elements still to come (right); at each
# x I first drop x itself from the right count, then add
# left[2x] * right[2x] to the answer, then move x into the left
# count. Everything is mod 1e9+7. O(n) time, O(n) space.
from collections import Counter
from typing import List


class Solution:
    def specialTriplets(self, nums: List[int]) -> int:
        MOD = 10 ** 9 + 7
        right = Counter(nums)
        left = Counter()
        ans = 0
        for x in nums:
            right[x] -= 1  # x itself is the middle, not a side element
            ans = (ans + left[2 * x] * right[2 * x]) % MOD
            left[x] += 1
        return ans
