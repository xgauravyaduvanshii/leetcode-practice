# LeetCode 4008. Minimum Initial Strength to Defeat All Monsters — Medium
# https://leetcode.com/problems/minimum-initial-strength-to-defeat-all-monsters/
# Submission 2209247861 — Accepted, Python3
#
# My thinking: strength only ever decreases by the monsters already
# fought, and a bonus only helps decide the current fight, never
# adding strength. So at monster i my remaining strength is the
# initial strength minus the sum of all earlier monsters, and I
# need initial - prefix + bonus >= monster. That forces initial to
# be at least prefix + monster - bonus whenever the bonus alone
# falls short; the answer is the largest such demand over all
# monsters. A difference array gives every monster's bonus in one
# left-to-right pass.
class Solution:
    def minInitialStrength(self, monsters: list[int], boosts: list[list[int]]) -> int:
        n = len(monsters)
        diff = [0] * (n + 1)
        for l, r, v in boosts:
            diff[l] += v
            if r + 1 < n:
                diff[r + 1] -= v
        answer = 0
        prefix = 0
        bonus = 0
        for i, m in enumerate(monsters):
            bonus += diff[i]
            if bonus < m:
                answer = max(answer, prefix + m - bonus)
            prefix += m
        return answer
