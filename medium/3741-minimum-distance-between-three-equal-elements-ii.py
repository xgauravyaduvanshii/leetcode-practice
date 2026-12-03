# LeetCode 3741. Minimum Distance Between Three Equal Elements II — Medium
# https://leetcode.com/problems/minimum-distance-between-three-equal-elements-ii/
# Submission 2208283148 — Accepted, Python3 (979/979)
#
# My thinking: for a fixed value, any three of its
# positions i < j < k give distance 2 * (k - i), so
# the cheapest triple for that value is three
# consecutive occurrences. I record every position
# per value as I scan, and each time a value has
# three or more positions I check the last three —
# that is the best triple ending here — keeping the
# smallest distance over all values. No value with
# three positions means the answer is -1.
class Solution:
    def minimumDistance(self, nums: List[int]) -> int:
        pos = {}
        ans = None
        for i, x in enumerate(nums):
            lst = pos.setdefault(x, [])
            lst.append(i)
            if len(lst) >= 3:
                d = 2 * (lst[-1] - lst[-3])
                if ans is None or d < ans:
                    ans = d
        return -1 if ans is None else ans
