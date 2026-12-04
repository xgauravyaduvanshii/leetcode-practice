# LeetCode 3969. Valid Subarrays With Matching Sum Digits I — Medium
# https://leetcode.com/problems/valid-subarrays-with-matching-sum-digits-i/
# Submission 2209105598 — Accepted, Python3
#
# My thinking: a subarray is valid when its sum's units digit and its
# leading digit are both x. I try every start index and extend the end
# one step at a time, keeping a running sum so each subarray costs O(1)
# to check. The units digit is sum % 10; the leading digit comes from
# dividing by 10 until only one digit is left. I count every subarray
# where both digits equal x.
class Solution:
    def countValidSubarrays(self, nums: list[int], x: int) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += nums[j]
                if s % 10 == x:
                    t = s
                    while t >= 10:
                        t //= 10
                    if t == x:
                        ans += 1
        return ans
