# LeetCode 4075. Longest Resilient Subarray I — Medium
# https://leetcode.com/problems/longest-resilient-subarray-i/
# Submission 2209445298 — Accepted, Python3
#
# My thinking: deleting one element from a subarray must leave a sum
# divisible by k, for every position. That forces all elements of
# the subarray to share the same remainder r mod k, and the total to
# satisfy (length-1)*r == 0 (mod k). So I scan the maximal blocks of
# equal remainder; a block with r = 0 contributes its whole length,
# and otherwise, with m = k / gcd(r, k), the longest resilient piece
# inside a block of length L is 1 + ((L-1)//m)*m.
class Solution:
    def resilientSubarray(self, nums: list[int], k: int) -> int:
        import math
        ans = 1
        n = len(nums)
        i = 0
        while i < n:
            r = nums[i] % k
            j = i
            while j < n and nums[j] % k == r:
                j += 1
            length = j - i
            if r == 0:
                ans = max(ans, length)
            else:
                m = k // math.gcd(r, k)
                ans = max(ans, 1 + ((length - 1) // m) * m)
            i = j
        return ans
