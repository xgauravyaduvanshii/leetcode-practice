# LeetCode 3447. Assign Elements to Groups with Constraints — Medium
# https://leetcode.com/problems/assign-elements-to-groups-with-constraints/
# Submission 2207397352 — Accepted, Python3

# My thinking:
# For a group of size g, what matters is which divisors of g appear
# in elements, and the smallest index among them. Checking every
# element against every group would be far too slow, so turn the
# question around: keep, for each distinct element value, its first
# index, then sieve over multiples. For a value v with first index j,
# every multiple m of v can be assigned element j, so record j as a
# candidate answer for m and keep the smallest candidate seen. After
# the sieve, the answer for a group is simply the recorded value for
# its size, or -1 if nothing was ever recorded. The sieve costs about
# max(groups) * (1 + 1/2 + 1/3 + ...) steps over the distinct values,
# which is fast for the limits here.


class Solution:
    def assignElements(self, groups: list[int], elements: list[int]) -> list[int]:
        first = {}
        for j, e in enumerate(elements):
            if e not in first:
                first[e] = j
        m = max(groups)
        INF = 10 ** 9
        best = [INF] * (m + 1)
        for v, j in first.items():
            # Every multiple of v can take element j.
            for x in range(v, m + 1, v):
                if j < best[x]:
                    best[x] = j
        return [best[g] if best[g] != INF else -1 for g in groups]
