# LeetCode 2763. Sum of Imbalance Numbers of All Subarrays — Hard
# https://leetcode.com/problems/sum-of-imbalance-numbers-of-all-subarrays/
# Submission 2211235800 — Accepted, Python3
#
# My thinking: for each left edge I extend the right
# edge while tracking the distinct values seen. Adding
# a value changes the imbalance by +1 when it lands
# apart from everything seen so far, -1 when it bridges
# both neighbours, and 0 otherwise; the first value of
# a subarray adds nothing. I add the running count for
# every subarray I form.

from typing import List


class Solution:
    def sumImbalanceNumbers(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            seen = set()
            cnt = 0
            for j in range(i, n):
                x = nums[j]
                if x in seen:
                    ans += cnt
                    continue
                if x - 1 in seen and x + 1 in seen:
                    cnt -= 1
                elif x - 1 not in seen and x + 1 not in seen:
                    if seen:
                        cnt += 1
                seen.add(x)
                ans += cnt
        return ans
