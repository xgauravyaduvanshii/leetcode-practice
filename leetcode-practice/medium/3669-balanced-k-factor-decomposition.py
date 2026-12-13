# LeetCode 3669. Balanced K-Factor Decomposition — Medium
# https://leetcode.com/problems/balanced-k-factor-decomposition/
# Submission 2208061896 — Accepted, Python3 (832/832)
#
# My thinking: any split into k factors can be reordered, so
# I search factorizations in non-decreasing order and keep the
# one with the smallest max - min. I enumerate n's divisors
# in sorted order and depth-first search: at each level pick
# the next divisor d of the remainder (d at least as large as
# the previous pick), and stop a branch as soon as d * d
# exceeds the remainder — the remaining factors are each at
# least d, so their product would exceed the remainder. When
# one factor is left it is forced to be the remainder itself,
# provided it is not smaller than the previous pick. The
# search space is tiny (n <= 1e5, k <= 5), so the enumeration
# finishes fast, and the best split found is optimal because
# every non-decreasing factorization is visited exactly once.
from math import isqrt


class Solution:
    def minDifference(self, n: int, k: int) -> List[int]:
        small = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
        divisors = sorted(set(small) | {n // d for d in small})
        best_split = []
        best_diff = 10 ** 9
        current = []

        def dfs(remainder, start, left):
            nonlocal best_split, best_diff
            if left == 1:
                if remainder < divisors[start]:
                    return
                candidate = current + [remainder]
                diff = max(candidate) - min(candidate)
                if diff < best_diff:
                    best_diff = diff
                    best_split = candidate
                return
            for index in range(start, len(divisors)):
                d = divisors[index]
                if d * d > remainder:
                    break
                if remainder % d != 0:
                    continue
                current.append(d)
                dfs(remainder // d, index, left - 1)
                current.pop()

        dfs(n, 0, k)
        return best_split
