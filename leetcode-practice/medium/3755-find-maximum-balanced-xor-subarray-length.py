# LeetCode 3755. Find Maximum Balanced XOR Subarray Length — Medium
# https://leetcode.com/problems/find-maximum-balanced-xor-subarray-length/
# Submission 2208404238 — Accepted, Python3 (598/598)
#
# My thinking: a subarray has XOR zero exactly when its two
# bounding prefix XORs are equal, and it has equal evens and
# odds exactly when its two bounding even-minus-odd counts
# are equal. So I track the pair (prefix XOR, even-odd
# balance) as I scan, remember the first index where each
# pair appeared, and the longest subarray ending here is the
# distance back to that first occurrence.
from typing import List


class Solution:
    def maxBalancedSubarray(self, nums: List[int]) -> int:
        earliest = {(0, 0): -1}
        prefix_xor = 0
        diff = 0
        answer = 0
        for i, x in enumerate(nums):
            prefix_xor ^= x
            diff += 1 if x % 2 == 0 else -1
            key = (prefix_xor, diff)
            if key in earliest:
                answer = max(answer, i - earliest[key])
            else:
                earliest[key] = i
        return answer
