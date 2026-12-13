# LeetCode 4093. Maximize Sum After At Most K Digit Rearrangements — Medium
# https://leetcode.com/problems/maximize-sum-after-at-most-k-digit-rearrangements/
# Submission 2209471651 — Accepted, Python3
#
# My thinking: rearranging one element's digits can only help that
# element, and its best form is its digits sorted descending — so
# each element has an independent gain (best minus current), and the
# gains do not interact. I take the largest gains from at most k
# rearrangements, skipping any that are not positive.
class Solution:
    def maximizeSum(self, nums: list[int], k: int) -> int:
        total = sum(nums)
        gains = []
        for x in nums:
            best = int(''.join(sorted(str(x), reverse=True)))
            gains.append(best - x)
        gains.sort(reverse=True)
        for i in range(min(k, len(gains))):
            if gains[i] > 0:
                total += gains[i]
        return total
