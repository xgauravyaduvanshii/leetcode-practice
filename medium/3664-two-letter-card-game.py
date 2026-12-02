# LeetCode 3664. Two-Letter Card Game — Medium
# https://leetcode.com/problems/two-letter-card-game/
# Submission 2208053384 — Accepted, Python3 (844/844)
#
# My thinking: only cards containing x can ever be used. A
# card "xx" pairs with any one-sided card (it differs from
# "xa" in exactly the second position and from "ax" in exactly
# the first), but two "xx" cards never pair with each other,
# and an "xa" card never pairs with a "by" card — the two
# sides (x first, x second) are independent except for how
# the "xx" cards are split between them. On one side, a card
# pairs only with a same-side card whose other letter is
# different, so with letter counts cnt, total sum and h "xx"
# cards assigned to this side, the most pairs is
# min((sum + h) // 2, sum - max(cnt) + h, sum): at most half
# the cards can pair up, at most sum - max(cnt) one-sided
# pairs can avoid the majority letter (each "xx" card then
# adds one more pair by consuming an otherwise stuck card),
# and every pair needs at least one one-sided card. I try
# every split of the "xx" cards between the two sides and
# take the best total. O(n) time, O(1) extra space (at most
# 10 letters per side).
from collections import Counter


class Solution:
    def score(self, cards: List[str], x: str) -> int:
        first = Counter()
        second = Counter()
        double = 0
        for card in cards:
            if card[0] == x and card[1] == x:
                double += 1
            elif card[0] == x:
                first[card[1]] += 1
            elif card[1] == x:
                second[card[0]] += 1

        def best_side(counts, wildcards):
            total = sum(counts.values())
            if total == 0:
                return 0
            most = max(counts.values())
            return min((total + wildcards) // 2, total - most + wildcards, total)

        best = 0
        for left_wildcards in range(double + 1):
            total = best_side(first, left_wildcards)
            total += best_side(second, double - left_wildcards)
            best = max(best, total)
        return best
