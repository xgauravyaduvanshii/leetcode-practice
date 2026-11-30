# LeetCode 3164. Find the Number of Good Pairs II — Medium
# https://leetcode.com/problems/find-the-number-of-good-pairs-ii/
# Submission 2206745716 — Accepted, Python3
#
# My thinking: a pair (a, b) is good when a is divisible by
# b * k. Count how many times each value v = y * k occurs in
# nums2, then for each distinct a in nums1 count how many of
# those v divide a — by enumerating a's divisors up to sqrt(a)
# and looking each one up in the frequency map. (The submitted
# code also has a numpy sieve fast path; this is its pure-Python
# divisor fallback, the same logic.)

import math
from collections import Counter
from typing import List


class Solution:
    def numberOfPairs(
        self, nums1: List[int], nums2: List[int], k: int
    ) -> int:
        max_a = max(nums1)
        freq2 = Counter()
        for y in nums2:
            v = y * k
            if v <= max_a:
                freq2[v] += 1
        cnt1 = Counter(nums1)
        ans = 0
        for a, c1 in cnt1.items():
            total = 0
            r = math.isqrt(a)
            for d in range(1, r + 1):
                if a % d == 0:
                    total += freq2.get(d, 0)
                    other = a // d
                    if other != d:
                        total += freq2.get(other, 0)
            ans += c1 * total
        return ans
