# LeetCode 4140. Count Pairs With Equal Digit Sum and Index Gap — Medium
# https://leetcode.com/problems/count-pairs-with-equal-digit-sum-and-index-gap/
# Submission 2215931002 — Accepted, Python3
#
# My thinking: a pair (i, j) counts when j - i is at
# least d and both numbers share a digit sum. I sweep
# j from left to right and keep counts of the digit
# sums of indices that have already become eligible
# (i <= j - d); each new j just adds the count for
# its own digit sum.

class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        def digit_sum(x):
            s = 0
            while x:
                s += x % 10
                x //= 10
            return s
        sums = [digit_sum(x) for x in nums]
        freq = {}
        ans = 0
        for j, v in enumerate(sums):
            i = j - d
            if i >= 0:
                freq[sums[i]] = freq.get(sums[i], 0) + 1
            ans += freq.get(v, 0)
        return ans
