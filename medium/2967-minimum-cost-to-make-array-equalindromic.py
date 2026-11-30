# LeetCode 2967. Minimum Cost to Make Array Equalindromic — Medium
# https://leetcode.com/problems/minimum-cost-to-make-array-equalindromic/
# Submission 2206238188 — Accepted, Python3
#
# My thinking: the cheapest palindrome to change every number to
# must sit near the median, because moving the target away from the
# median only grows the total distance. So I take the median and
# build the few palindromes around it — same length, one shorter,
# one longer, plus the all-9s and 10...01 edge cases — then keep the
# nearest palindrome below and the nearest above, and return the
# smaller of their total costs. A palindrome is built by mirroring
# its first half.

from typing import List


class Solution:
    def minimumCost(self, nums: List[int]) -> int:
        nums.sort()
        m = nums[len(nums) // 2]

        def build(prefix, odd):
            s = str(prefix)
            if odd:
                return int(s + s[-2::-1])
            return int(s + s[::-1])

        s = str(m)
        length = len(s)
        cands = set()
        for ln in (length - 1, length, length + 1):
            if ln <= 0:
                continue
            half = (ln + 1) // 2
            if ln == length:
                base = int(s[:half])
            else:
                base = 10 ** (half - 1)
            for p in (base - 1, base, base + 1):
                if p > 0:
                    cands.add(build(p, ln % 2 == 1))
        if length > 1:
            cands.add(10 ** (length - 1) - 1)
        cands.add(10 ** length + 1)

        picks = []
        below = [c for c in cands if c <= m]
        above = [c for c in cands if c >= m]
        if below:
            picks.append(max(below))
        if above:
            picks.append(min(above))
        return min(sum(abs(x - p) for x in nums) for p in picks)
