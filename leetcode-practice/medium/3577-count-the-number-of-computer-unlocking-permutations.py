# LeetCode 3577. Count the Number of Computer Unlocking Permutations — Medium
# https://leetcode.com/problems/count-the-number-of-computer-unlocking-permutations/
# Submission 2207832085 — Accepted, Python3 (833/833)
#
# My thinking: every computer except 0 is unlocked through a chain
# that starts at computer 0, and each step of the chain needs a
# strictly lower complexity than the computer it unlocks — so every
# unlocked computer has a higher complexity than computer 0. If any
# computer has complexity <= complexity[0] it can never be unlocked
# and the answer is 0. Otherwise computer 0 alone can unlock any of
# the rest, so every ordering of the other n-1 computers works:
# (n-1)! mod 1e9+7.
from typing import List


class Solution:
    def countPermutations(self, complexity: List[int]) -> int:
        MOD = 10 ** 9 + 7
        root = complexity[0]
        if any(c <= root for c in complexity[1:]):
            return 0
        ans = 1
        for i in range(2, len(complexity)):
            ans = ans * i % MOD
        return ans
