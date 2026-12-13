# LeetCode 4011. Count Subarrays With Even Odd Ratio I — Medium
# https://leetcode.com/problems/count-subarrays-with-even-odd-ratio-i/
# Submission 2209249843 — Accepted, Python3
#
# My thinking: for a subarray, let x be the count of even numbers
# and y the count of odd numbers. It is valid when y > 0 and
# x / y <= a / b, which cross-multiplied (all counts non-negative)
# is b*x <= a*y. Prefix counts of evens and odds give x and y for
# any subarray in O(1), so I simply check every pair of endpoints
# — n is at most 1000, so the O(n^2) scan is fast enough.
class Solution:
    def countRatioSubarrays(self, nums: list[int], a: int, b: int) -> int:
        n = len(nums)
        even_prefix = [0] * (n + 1)
        odd_prefix = [0] * (n + 1)
        for i, v in enumerate(nums):
            even_prefix[i + 1] = even_prefix[i] + (1 if v % 2 == 0 else 0)
            odd_prefix[i + 1] = odd_prefix[i] + (1 if v % 2 == 1 else 0)
        ans = 0
        for r in range(1, n + 1):
            for l in range(r):
                x = even_prefix[r] - even_prefix[l]
                y = odd_prefix[r] - odd_prefix[l]
                if y > 0 and b * x <= a * y:
                    ans += 1
        return ans
