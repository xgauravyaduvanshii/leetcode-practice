# LeetCode 3218. Minimum Cost for Cutting Cake I — Medium
# https://leetcode.com/problems/minimum-cost-for-cutting-cake-i/
# Submission 2206772419 — Accepted, Python3
#
# My thinking: every cut must be made; a horizontal cut costs
# its price times the current number of vertical pieces, and
# vice versa. Doing the expensive cuts first — while the piece
# count in the other direction is still small — is optimal
# (greedy by descending cost). Sort all cuts together by cost
# descending and accumulate.

from typing import List


class Solution:
    def minimumCost(self, m: int, n: int, horizontalCut: List[int], verticalCut: List[int]) -> int:
        cuts = [(c, 0) for c in horizontalCut] + [(c, 1) for c in verticalCut]
        cuts.sort(reverse=True)
        h_pieces = 1
        v_pieces = 1
        total = 0
        for cost, kind in cuts:
            if kind == 0:
                total += cost * v_pieces
                h_pieces += 1
            else:
                total += cost * h_pieces
                v_pieces += 1
        return total
