# LeetCode 2834. Find the Minimum Possible Sum of a Beautiful Array — Medium
# https://leetcode.com/problems/find-the-minimum-possible-sum-of-a-beautiful-array/
# Submission 2205343271 — Accepted, Python3
#
# My thinking: the same construction as 2829 — take
# 1..target//2, then target, target+1, ... — but n can be
# 10^9, so both parts are summed as arithmetic series in
# closed form and reduced modulo 1,000,000,007 at the end.
class Solution:
    def minimumPossibleSum(self, n: int, target: int) -> int:
        mod = 10 ** 9 + 7
        take = min(n, target // 2)
        total = take * (take + 1) // 2
        rest = n - take
        total += rest * target + rest * (rest - 1) // 2
        return total % mod
