# LeetCode 3462. Maximum Sum With at Most K Elements — Medium
# https://leetcode.com/problems/maximum-sum-with-at-most-k-elements/
# Submission 2207430913 — Accepted, Python3

# My thinking:
# The rows do not interact except through the shared budget k and the
# per-row caps, so each row is independent: from row i I want its
# largest values, and never more than limits[i] of them. All values
# are non-negative, so taking an extra element never hurts — I take
# exactly the best ones I am allowed. I sort each row from large to
# small, keep its top limits[i] values, throw all the kept values from
# every row into one pool, and take the k largest of the pool. Their
# sum is the answer: any feasible pick can be swapped, row by row, for
# the row's largest values without losing sum, and the pool's k largest
# are the best k values any feasible pick could hold.


class Solution:
    def maxSum(self, grid: list[list[int]], limits: list[int], k: int) -> int:
        candidates = []
        for row, lim in zip(grid, limits):
            # The row's largest values, at most limits[i] of them.
            candidates.extend(sorted(row, reverse=True)[:lim])
        candidates.sort(reverse=True)
        return sum(candidates[:k])
