# LeetCode 3020. Find the Maximum Number of Elements in Subset — Medium
# https://leetcode.com/problems/find-the-maximum-number-of-elements-in-subset/
# Submission 2206367018 — Accepted, Python3
#
# My thinking: a valid subset is a mountain x, x^2, x^4, ... up to a
# peak and back down, so every level except the peak needs two copies
# and the peak needs one. For each starting value I climb the
# squaring chain while the next level exists, adding two per level,
# then add one for the peak. The value 1 is special because 1 squared
# is still 1, so any odd number of 1s forms a mountain on its own —
# all of them if the count is odd, all but one if it is even.

from collections import Counter
from typing import List


class Solution:
    def maximumLength(self, nums: List[int]) -> int:
        cnt = Counter(nums)
        ans = 1
        ones = cnt.get(1, 0)
        if ones:
            ans = max(ans, ones if ones % 2 else ones - 1)
        for x in cnt:
            if x == 1:
                continue
            cur = x
            length = 0
            while True:
                if (
                    cnt.get(cur, 0) >= 2
                    and cur * cur <= 10**9
                    and cnt.get(cur * cur, 0) >= 1
                ):
                    length += 2
                    cur *= cur
                elif cnt.get(cur, 0) >= 1:
                    length += 1
                    break
                else:
                    break
            ans = max(ans, length)
        return ans
