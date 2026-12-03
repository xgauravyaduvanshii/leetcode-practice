# LeetCode 3890. Integers With Multiple Sum of Two Cubes — Medium
# https://leetcode.com/problems/integers-with-multiple-sum-of-two-cubes/
# Submission 2208870729 — Accepted, Python3 (653/653)
#
# My thinking: any cube in a representation is at most n,
# so a and b are both at most the cube root of n — about
# 1000 when n is 10**9 — which keeps the number of pairs
# small. I list every cube up to n, then enumerate every
# pair a <= b, add one to the count of the sum a**3 + b**3,
# and stop the inner loop early once the sum passes n since
# the cubes are increasing. Any sum reached by at least two
# distinct pairs is good, and sorting those sums gives the
# answer. About 500,000 pairs in the worst case, so O(n^{2/3})
# time and space.
class Solution:
    def findGoodIntegers(self, n: int) -> list[int]:
        cubes = []
        a = 1
        while a ** 3 <= n:
            cubes.append(a ** 3)
            a += 1
        counts = {}
        m = len(cubes)
        for i in range(m):
            for j in range(i, m):
                s = cubes[i] + cubes[j]
                if s > n:
                    break
                counts[s] = counts.get(s, 0) + 1
        return sorted(x for x, c in counts.items() if c >= 2)
