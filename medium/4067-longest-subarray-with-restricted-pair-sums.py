# LeetCode 4067. Longest Subarray With Restricted Pair Sums — Medium
# https://leetcode.com/problems/longest-subarray-with-restricted-pair-sums/
# Submission 2209437157 — Accepted, Python3
#
# My thinking: a subarray is valid when no three distinct indices
# i, j, k inside it satisfy nums[i] + nums[j] == nums[k]. I slide a
# window and keep value frequencies plus `bad`, the number of
# violating triples in the window. Adding x creates a triple either
# as the sum (a pair already in the window adding to x) or as an
# addend (a pair y, x+y already in the window); removing the leftmost
# value subtracts the triples it took part in. While bad > 0 I shrink
# from the left; the longest window seen is the answer.
class Solution:
    def maxSubarray(self, nums: List[int]) -> int:
        freq = [0] * 501
        bad = 0
        ans = 0
        left = 0

        def as_sum(x):
            c = 0
            for a in range(1, x):
                b = x - a
                if a < b:
                    c += freq[a] * freq[b]
                elif a == b:
                    c += freq[a] * (freq[a] - 1) // 2
            return c

        def as_addend(x):
            c = 0
            for y in range(1, 501 - x):
                if freq[y] and freq[x + y]:
                    c += freq[y] * freq[x + y]
            return c

        for right, x in enumerate(nums):
            bad += as_sum(x) + as_addend(x)
            freq[x] += 1
            while bad > 0:
                y = nums[left]
                freq[y] -= 1
                bad -= as_sum(y) + as_addend(y)
                left += 1
            ans = max(ans, right - left + 1)
        return ans
