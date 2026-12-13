# LeetCode 3759. Count Elements With at Least K Greater Values — Medium
# https://leetcode.com/problems/count-elements-with-at-least-k-greater-values/
# Submission 2208412990 — Accepted, Python3 (927/927)
#
# My thinking: an element has at least k greater elements
# exactly when it is strictly below the k-th largest value,
# because the k largest values are all greater than anything
# below them and nothing else is. So I sort once, read off
# that threshold, and count how many elements sit below it;
# k = 0 qualifies everything since zero greater elements are
# always available.
from typing import List


class Solution:
    def countElements(self, nums: List[int], k: int) -> int:
        if k == 0:
            return len(nums)
        threshold = sorted(nums)[-k]
        return sum(1 for x in nums if x < threshold)
