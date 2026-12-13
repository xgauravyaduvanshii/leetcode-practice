# LeetCode 2845. Count of Interesting Subarrays — Medium
# https://leetcode.com/problems/count-of-interesting-subarrays/
# Submission 2205355201 — Accepted, Python3
#
# My thinking: let pref count how many "interesting"
# elements (nums[i] % modulo == k) appear so far. A
# subarray is interesting exactly when the difference of
# its two prefix counts is congruent to k modulo modulo,
# so for each new prefix value I count how many earlier
# prefixes had the matching residue.
from collections import Counter


class Solution:
    def countInterestingSubarrays(self, nums: list[int], modulo: int, k: int) -> int:
        freq = Counter({0: 1})
        pref = 0
        ans = 0
        for v in nums:
            if v % modulo == k:
                pref += 1
            ans += freq[(pref - k) % modulo]
            freq[pref % modulo] += 1
        return ans
