# LeetCode 2961. Double Modular Exponentiation — Medium
# https://leetcode.com/problems/double-modular-exponentiation/
# Submission 2206135608 — Accepted, Python3
#
# My thinking: for each quadruple [a, b, c, m] the value is
# ((a^b) mod 10)^c mod m. Python's three-argument pow does each
# modular power directly, so I just check every index against the
# target and keep the ones that match.
class Solution:
    def getGoodIndices(self, variables: List[List[int]], target: int) -> List[int]:
        res = []
        for i, (a, b, c, m) in enumerate(variables):
            if pow(pow(a, b, 10), c, m) == target:
                res.append(i)
        return res
