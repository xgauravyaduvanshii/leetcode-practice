# LeetCode 3265. Count Almost Equal Pairs I — Medium
# https://leetcode.com/problems/count-almost-equal-pairs-i/
# Submission 2206963834 — Accepted, Python3

# My thinking:
# Two numbers are almost equal when one of them can be turned into the other
# by swapping at most one pair of digits. I check both directions, because a
# swap can drop a leading zero: 30 can become 3, but 3 can never become 30.
# For each number I build the set of all values it can reach — itself plus
# every one-swap result, where int() drops any leading zeros — and then a
# pair counts when the second number sits in the first one's set or the
# first sits in the second one's. With at most 100 numbers, checking every
# pair this way is trivial.

from typing import List


class Solution:
    def countPairs(self, nums: List[int]) -> int:
        def reachable(x: int) -> set:
            digits = list(str(x))
            out = {x}
            for p in range(len(digits)):
                for q in range(p + 1, len(digits)):
                    digits[p], digits[q] = digits[q], digits[p]
                    out.add(int("".join(digits)))
                    digits[p], digits[q] = digits[q], digits[p]
            return out

        reaches = [reachable(x) for x in nums]
        ans = 0
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[j] in reaches[i] or nums[i] in reaches[j]:
                    ans += 1
        return ans
