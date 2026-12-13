# LeetCode 2829. Determine the Minimum Sum of a k-avoiding Array — Medium
# https://leetcode.com/problems/determine-the-minimum-sum-of-a-k-avoiding-array/
# Submission 2205334420 — Accepted, Python3
#
# My thinking: to avoid any pair summing to k, take the
# small numbers 1..k//2 (each one's partner k-x is larger
# and not taken), then jump past k — any number >= k cannot
# pair with a positive number to sum to k — and take
# k, k+1, ... until the array has n numbers. Taking the
# smallest available numbers at every step gives the
# minimum sum.
class Solution:
    def minimumSum(self, n: int, k: int) -> int:
        take = min(n, k // 2)
        total = take * (take + 1) // 2
        rest = n - take
        total += rest * k + rest * (rest - 1) // 2
        return total
