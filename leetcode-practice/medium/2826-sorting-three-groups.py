# LeetCode 2826. Sorting Three Groups — Medium
# https://leetcode.com/problems/sorting-three-groups/
# Submission 2205331984 — Accepted, Python3
#
# My thinking: removing the fewest elements to leave a
# non-decreasing array means keeping the longest subsequence
# that already looks like some 1s, then 2s, then 3s. Track
# a = best length of a 1s-only subsequence, b = best of a
# 1s-then-2s subsequence, c = best of a 1s-2s-3s one. A 3 can
# extend a subsequence ending in 1s, 2s or 3s, so its update
# takes the max of all three (that is the step the first
# version missed). The longest non-decreasing subsequence
# ends in 1s, 2s or 3s, so the answer is the length minus
# the best of the three — not just minus c.
class Solution:
    def minimumOperations(self, nums: list[int]) -> int:
        a = b = c = 0
        for x in nums:
            if x == 1:
                a += 1
            elif x == 2:
                b = max(b + 1, a + 1)
            else:
                c = max(c + 1, b + 1, a + 1)
        return len(nums) - max(a, b, c)
