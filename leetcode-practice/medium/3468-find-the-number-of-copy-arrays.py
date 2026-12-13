# LeetCode 3468. Find the Number of Copy Arrays — Medium
# https://leetcode.com/problems/find-the-number-of-copy-arrays/
# Submission 2207436132 — Accepted, Python3

# My thinking:
# A copy array must keep every step of the original, so copy[i] -
# copy[i-1] equals original[i] - original[i-1] for every i. That pins
# the whole copy down to a single shift: copy[i] = original[i] + d
# for one constant d. The bounds then say u[i] <= original[i] + d <=
# v[i], which is the same as d lying in [u[i] - original[i],
# v[i] - original[i]] for each i. Intersecting all those intervals
# leaves one interval [lo, hi] of shifts that work, and every integer
# in it gives a different valid copy. If lo is past hi, no shift works
# and the answer is 0.


class Solution:
    def countArrays(self, original: list[int], bounds: list[list[int]]) -> int:
        lo = max(u - o for o, (u, v) in zip(original, bounds))
        hi = min(v - o for o, (u, v) in zip(original, bounds))
        return max(0, hi - lo + 1)
