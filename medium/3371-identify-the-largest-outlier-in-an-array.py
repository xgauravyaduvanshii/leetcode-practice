# LeetCode 3371. Identify the Largest Outlier in an Array — Medium
# https://leetcode.com/problems/identify-the-largest-outlier-in-an-array/
# Submission 2207253581 — Accepted, Python3

# My thinking:
# Call the total of the whole array S. If a value v is the outlier and
# some other value u is the sum element, then the special numbers add
# up to u, and together with v and u they make S — so u must equal
# (S - v) / 2. I count how many times each value appears, then try
# every value as the outlier: when S - v is even and the needed sum
# value u is present at a different index (if u equals v I need it to
# appear at least twice, once for the outlier and once for the sum
# element), v is a possible outlier, and I keep the largest one.

from collections import Counter
from typing import List


class Solution:
    def getLargestOutlier(self, nums: List[int]) -> int:
        total = sum(nums)
        cnt = Counter(nums)
        best = None
        for v in nums:
            rem = total - v
            if rem % 2 != 0:
                continue
            u = rem // 2
            # How many copies of u are left for the sum element once
            # index of v is taken: one fewer if u happens to equal v.
            need = cnt[u] - (1 if u == v else 0)
            if need > 0 and (best is None or v > best):
                best = v
        return best
