# LeetCode 4058. Maximum Pulse Value After One Subarray Rotation — Medium
# https://leetcode.com/problems/maximum-pulse-value-after-one-subarray-rotation/
# Submission 2209418491 — Accepted, Python3
#
# My thinking: the pulse is the alternating sum, so I keep its prefix
# sums P. Left-rotating nums[l..r] by one moves nums[l] to position r
# and shifts the rest left; the change in the pulse depends only on
# the parities of l and r and on P, and it can be written using the
# best prefix P[l] or P[l+1] of the matching parity seen so far. I
# scan r from 1 upward, keep the best prefixes per parity, and take
# the largest gain (or 0, doing nothing). The answer is the original
# pulse P[n] plus that gain.
class Solution:
    def maxValue(self, nums: List[int]) -> int:
        n = len(nums)
        P = [0] * (n + 1)
        for i, x in enumerate(nums):
            P[i + 1] = P[i] + (x if i % 2 == 0 else -x)
        best = 0
        NEG = float("-inf")
        max_pl = [NEG, NEG]
        max_pl1 = [NEG, NEG]
        for r in range(1, n):
            l = r - 1
            p = l & 1
            if P[l] > max_pl[p]:
                max_pl[p] = P[l]
            if P[l + 1] > max_pl1[p]:
                max_pl1[p] = P[l + 1]
            pr = r & 1
            gain = 2 * (max_pl1[pr] - P[r + 1])
            gain2 = 2 * (max_pl[1 - pr] - P[r + 1])
            if gain2 > gain:
                gain = gain2
            if gain > best:
                best = gain
        return P[n] + best
