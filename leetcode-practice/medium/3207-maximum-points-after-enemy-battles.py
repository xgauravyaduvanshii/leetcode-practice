# LeetCode 3207. Maximum Points After Enemy Battles — Medium
# https://leetcode.com/problems/maximum-points-after-enemy-battles/
# Submission 2206766136 — Accepted, Python3
#
# My thinking: mark every enemy except the weakest as defeated
# to collect their energy, then spend it all battling the
# weakest enemy over and over — each battle costs its energy
# and earns one point. If the starting energy cannot even
# afford the weakest enemy once, no point is possible. Total
# spendable energy is currentEnergy plus all energies except
# the smallest, so the points are total // smallest.

from typing import List


class Solution:
    def maximumPoints(self, enemyEnergies: List[int], currentEnergy: int) -> int:
        enemyEnergies.sort()
        smallest = enemyEnergies[0]
        if currentEnergy < smallest:
            return 0
        total = currentEnergy + sum(enemyEnergies[1:])
        return total // smallest
