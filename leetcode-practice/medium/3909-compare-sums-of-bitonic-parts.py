# LeetCode 3909. Compare Sums of Bitonic Parts — Medium
# https://leetcode.com/problems/compare-sums-of-bitonic-parts/
# Submission 2208891939 — Accepted, Python3 (1011/1011 testcases)
#
# My thinking: a bitonic array rises strictly to one peak and then
# falls strictly, so the peak is simply the largest element. I add
# up the ascending part from the start through the peak and the
# descending part from the peak to the end — the peak is counted in
# both, exactly as the statement asks. If the ascending sum is
# larger I return 0, if the descending sum is larger I return 1,
# and if they are equal I return -1. One scan to find the peak and
# two short sums, O(n) time.
class Solution:
    def compareBitonicSums(self, nums: list[int]) -> int:
        peak = max(range(len(nums)), key=lambda i: nums[i])
        asc = sum(nums[:peak + 1])
        desc = sum(nums[peak:])
        if asc > desc:
            return 0
        if desc > asc:
            return 1
        return -1
