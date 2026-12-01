# LeetCode 3494. Find the Minimum Amount of Time to Brew Potions — Medium
# https://leetcode.com/problems/find-the-minimum-amount-of-time-to-brew-potions/
# Submission 2207470977 — Accepted, Python3
#
# My thinking: a potion has to flow from wizard to wizard with no
# waiting in between, so the whole potion is one solid block: if it
# starts at time s, wizard i finishes it at s + (skill[0] + ... +
# skill[i]) * mana. Wizard i can only start this potion once he has
# finished the previous one, so s must be at least finish[i] minus the
# time the potion spends with the wizards before i, for every i — take
# the largest of those lower bounds. Then every wizard's finish time
# for this potion is s plus his prefix sum times the mana, and the last
# wizard's finish time after the last potion is the answer. One pass
# per potion over the wizards, O(n * m) time and O(n) space.
from typing import List


class Solution:
    def minTime(self, skill: List[int], mana: List[int]) -> int:
        n = len(skill)
        pref = []
        total = 0
        for v in skill:
            total += v
            pref.append(total)
        finish = [0] * n
        for mj in mana:
            start = 0
            for i in range(n):
                before = pref[i - 1] if i else 0
                cand = finish[i] - before * mj
                if cand > start:
                    start = cand
            for i in range(n):
                finish[i] = start + pref[i] * mj
        return finish[-1]
