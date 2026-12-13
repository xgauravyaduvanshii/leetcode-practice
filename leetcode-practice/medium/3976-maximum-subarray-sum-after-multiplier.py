# LeetCode 3976. Maximum Subarray Sum After Multiplier — Medium
# https://leetcode.com/problems/maximum-subarray-sum-after-multiplier/
# Submission 2209123043 — Accepted, Python3
#
# My thinking: I must pick exactly one subarray and multiply (or
# divide) every number in it by k, then take the best subarray sum of
# the changed array — the operated block and the answer subarray may
# be different. Scanning left to right I keep four best sums for
# subarrays ending at the current element: dp0 with the operation not
# yet used inside this subarray, dp1 with a multiplied block ending
# here, dp2 with a divided block ending here, and dp3 with the
# operated block already finished so this element stays plain. Each
# state either starts a fresh subarray here or extends the matching
# previous state. Division truncates toward zero — positive numbers
# floor, negative numbers ceil — and Python's // floors, so I divide
# the absolute value and put the sign back. The answer is the best of
# the four states over all positions.
from typing import List


class Solution:
    def maxSubarraySum(self, nums: List[int], k: int) -> int:
        NEG = -10**18
        x0 = nums[0]
        dp0 = x0
        dp1 = x0 * k
        dp2 = abs(x0) // k if x0 >= 0 else -(abs(x0) // k)
        dp3 = NEG
        ans = max(dp0, dp1, dp2)
        for x in nums[1:]:
            m = x * k
            d = abs(x) // k if x >= 0 else -(abs(x) // k)
            ndp0 = max(x, dp0 + x)
            ndp1 = max(m, dp0 + m, dp1 + m)
            ndp2 = max(d, dp0 + d, dp2 + d)
            ndp3 = max(dp1 + x, dp2 + x, dp3 + x)
            dp0, dp1, dp2, dp3 = ndp0, ndp1, ndp2, ndp3
            ans = max(ans, dp0, dp1, dp2, dp3)
        return ans
