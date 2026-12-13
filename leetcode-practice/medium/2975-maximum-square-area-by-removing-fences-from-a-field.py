# LeetCode 2975. Maximum Square Area by Removing Fences From a Field — Medium
# https://leetcode.com/problems/maximum-square-area-by-removing-fences-from-a-field/
# Submission 2206248832 — Accepted, Python3
#
# My thinking: a square's side must be a gap between two horizontal
# fences (including the field edges 1 and m) and also a gap between
# two vertical fences (edges 1 and n). So I collect every possible
# horizontal gap into a set, then check every vertical gap against
# that set and keep the biggest one that appears in both. If no gap
# matches, there is no square and I return -1; otherwise the answer
# is the best side squared, modulo 1_000_000_007.

from typing import List


class Solution:
    def maximizeSquareArea(self, m: int, n: int, hFences: List[int], vFences: List[int]) -> int:
        hFences = hFences + [1, m]
        vFences = vFences + [1, n]
        h_diffs = set()
        for i in range(len(hFences)):
            for j in range(i + 1, len(hFences)):
                h_diffs.add(abs(hFences[i] - hFences[j]))
        best = 0
        for i in range(len(vFences)):
            for j in range(i + 1, len(vFences)):
                d = abs(vFences[i] - vFences[j])
                if d in h_diffs and d > best:
                    best = d
        if best == 0:
            return -1
        return (best * best) % 1000000007
