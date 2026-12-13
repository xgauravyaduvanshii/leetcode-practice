# LeetCode 3021. Alice and Bob Playing Flower Game — Medium
# https://leetcode.com/problems/alice-and-bob-playing-flower-game/
# Submission 2206370611 — Accepted, Python3
#
# My thinking: one flower is picked every turn and the player who
# picks the last one wins, so with x + y flowers Alice (who moves
# first) wins exactly when x + y is odd. That needs one lane odd and
# the other even, so I count the odd and even choices in each range
# and multiply: odd n times even m, plus even n times odd m.

class Solution:
    def flowerGame(self, n: int, m: int) -> int:
        odd_n, even_n = (n + 1) // 2, n // 2
        odd_m, even_m = (m + 1) // 2, m // 2
        return odd_n * even_m + even_n * odd_m
