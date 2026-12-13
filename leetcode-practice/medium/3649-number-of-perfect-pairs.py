# LeetCode 3649. Number of Perfect Pairs — Medium
# https://leetcode.com/problems/number-of-perfect-pairs/
# Submission 2208024802 — Accepted, Python3 (812/812)
#
# My thinking: for a pair a, b the two conditions are
# equivalent, after ordering by absolute value, to the larger
# absolute value being at most twice the smaller one. (With
# x = min(|a|,|b|) and y = max(|a|,|b|), the conditions say
# y - x <= x and y + x >= y, and the binding one is y <= 2x;
# the signs of a and b never matter.) So I sort the absolute
# values and, for each left index i, advance a right pointer j
# while a[j] <= 2 * a[i]: every index strictly between i and j
# pairs perfectly with i, which adds j - i - 1 pairs. The
# pointer only moves forward, so the whole count is O(n log n)
# for the sort plus O(n) for the scan.
class Solution:
    def perfectPairs(self, nums: List[int]) -> int:
        a = sorted(abs(x) for x in nums)
        n = len(a)
        ans = 0
        j = 0
        for i in range(n):
            if j < i + 1:
                j = i + 1
            while j < n and a[j] <= 2 * a[i]:
                j += 1
            ans += j - i - 1
        return ans
