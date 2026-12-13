# LeetCode 2866. Beautiful Towers II — Medium
# https://leetcode.com/problems/beautiful-towers-ii/
# Submission 2205941442 — Accepted, Python3
#
# My thinking: pick a peak tower i. To its left the heights must
# never rise as I walk away from the peak, so every tower left of
# i is capped by the smallest max-height seen so far from i — and
# the same mirrored to the right. I sweep once from the left with
# a monotonic stack that remembers, for each distinct height, how
# many towers it covers; when a shorter tower shows up I pop the
# taller ones and re-count them at the shorter height. That gives
# left[i], the best sum of a mountain ending at i. A mirrored
# sweep gives right[i]. The peak tower is counted in both, so the
# answer is the largest left[i] + right[i] - maxHeights[i].
from typing import List


class Solution:
    def maximumSumOfHeights(self, maxHeights: List[int]) -> int:
        n = len(maxHeights)
        left = [0] * n
        stack = []
        total = 0
        for i, h in enumerate(maxHeights):
            cnt = 1
            while stack and stack[-1][0] > h:
                hh, cc = stack.pop()
                total -= hh * cc
                cnt += cc
            stack.append((h, cnt))
            total += h * cnt
            left[i] = total
        right = [0] * n
        stack = []
        total = 0
        for i in range(n - 1, -1, -1):
            h = maxHeights[i]
            cnt = 1
            while stack and stack[-1][0] > h:
                hh, cc = stack.pop()
                total -= hh * cc
                cnt += cc
            stack.append((h, cnt))
            total += h * cnt
            right[i] = total
        return max(left[i] + right[i] - maxHeights[i] for i in range(n))
