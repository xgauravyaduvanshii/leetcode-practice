# LeetCode 2948. Make Lexicographically Smallest Array by Swapping Elements — Medium
# https://leetcode.com/problems/make-lexicographically-smallest-array-by-swapping-elements/
# Submission 2206130579 — Accepted, Python3
#
# My thinking: two values can be swapped when they differ by at most
# limit, so after sorting the values, every run of values whose
# neighbours are within limit of each other can be rearranged freely
# among themselves. In each such group I put the smallest values on
# the smallest indices, which gives the lexicographically smallest
# array overall.
class Solution:
    def lexicographicallySmallestArray(self, nums: List[int], limit: int) -> List[int]:
        n = len(nums)
        pairs = sorted((v, i) for i, v in enumerate(nums))
        res = [0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and pairs[j + 1][0] - pairs[j][0] <= limit:
                j += 1
            indices = sorted(p[1] for p in pairs[i:j + 1])
            values = [p[0] for p in pairs[i:j + 1]]
            for idx, val in zip(indices, values):
                res[idx] = val
            i = j + 1
        return res
