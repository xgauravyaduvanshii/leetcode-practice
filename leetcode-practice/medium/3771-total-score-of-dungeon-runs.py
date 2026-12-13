# LeetCode 3771. Total Score of Dungeon Runs — Medium
# https://leetcode.com/problems/total-score-of-dungeon-runs/
# Submission 2208433238 — Accepted, Python3 (977/977)
#
# My thinking: for a run starting at room j, the health on entering
# room i is hp minus the damage taken so far, so room i scores a
# point exactly when the prefix damage before i is at most
# hp - requirement[i]. For a fixed end room j, the starts that fail
# are the ones whose prefix damage is already too large — I count
# those with a binary search over the prefix sums (which are
# non-decreasing, since damage is positive). Total pairs minus the
# failing pairs is the answer.
from bisect import bisect_left
from typing import List


class Solution:
    def totalScore(self, hp: int, damage: List[int], requirement: List[int]) -> int:
        n = len(damage)
        pref = [0] * (n + 1)
        for i, d in enumerate(damage):
            pref[i + 1] = pref[i] + d
        total = n * (n + 1) // 2
        bad = 0
        for j in range(n):
            threshold = requirement[j] - hp + pref[j + 1]
            bad += bisect_left(pref, threshold, 0, j + 1)
        return total - bad
