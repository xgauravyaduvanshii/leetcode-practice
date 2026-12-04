# LeetCode 3979. Maximum Valid Pair Sum — Medium
# https://leetcode.com/problems/maximum-valid-pair-sum/
# Submission 2209129432 — Accepted, Python3
#
# My thinking: a valid pair is (i, j) with j - i >= k, so for each
# right index j the best partner is the largest nums[i] among all
# i <= j - k. I sweep j from k upward, keeping that running best
# in a single variable and updating it with nums[j - k] before I
# use it — that is the only new candidate that becomes allowed at
# this j. The answer is the best sum of the running best and nums[j].
class Solution:
    def maxValidPairSum(self, nums: list[int], k: int) -> int:
        best = nums[0]
        ans = -10 ** 18
        for j in range(k, len(nums)):
            best = max(best, nums[j - k])
            ans = max(ans, best + nums[j])
        return ans
