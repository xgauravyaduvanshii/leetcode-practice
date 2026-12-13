# LeetCode 3960. Frequency Balance Subarray — Medium
# https://leetcode.com/problems/frequency-balance-subarray/
# Submission 2208987038 — Accepted, Python3 (922/922 testcases)
#
# My thinking: I try every left edge and grow the right edge one
# step at a time, keeping the count of each value (freq), the count
# of each frequency (fof), and how many distinct values the window
# holds. A window is balanced when it has a single distinct value,
# or when exactly two frequencies appear and the larger is twice the
# smaller — I can check that from fof in constant time. Every
# window is examined once, so the longest balanced one I see is
# the answer.
from typing import List


class Solution:
    def getLength(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 1
        for i in range(n):
            freq = {}
            fof = {}
            distinct = 0
            for j in range(i, n):
                x = nums[j]
                old = freq.get(x, 0)
                if old:
                    fof[old] -= 1
                    if fof[old] == 0:
                        del fof[old]
                else:
                    distinct += 1
                new = old + 1
                freq[x] = new
                fof[new] = fof.get(new, 0) + 1
                if distinct == 1:
                    ans = max(ans, j - i + 1)
                elif len(fof) == 2:
                    a, b = sorted(fof)
                    if b == 2 * a:
                        ans = max(ans, j - i + 1)
        return ans
