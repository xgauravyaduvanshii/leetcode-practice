# LeetCode 4066. Maximum Equal Adjacent Pairs After at Most One Replacement — Medium
# https://leetcode.com/problems/maximum-equal-adjacent-pairs-after-at-most-one-replacement/
# Submission 2209432873 — Accepted, Python3
#
# My thinking: one operation rewrites every occurrence of a value x
# as y, so it can turn every adjacent pair {x, y} into an equal pair
# at once, while the pairs that are already equal stay equal. The
# best choice is therefore the most frequent unordered pair of
# distinct adjacent values; the answer is the already-equal pairs
# plus that frequency (or just the already-equal pairs if there is
# no unequal pair).
from collections import Counter


class Solution:
    def maxEqualAdjacentPairs(self, nums: list[int]) -> int:
        base = 0
        cnt = Counter()
        for a, b in zip(nums, nums[1:]):
            if a == b:
                base += 1
            else:
                cnt[(a, b) if a < b else (b, a)] += 1
        return base + (max(cnt.values()) if cnt else 0)
