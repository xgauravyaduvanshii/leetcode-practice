# LeetCode 3457. Eat Pizzas! — Medium
# https://leetcode.com/problems/eat-pizzas/
# Submission 2207409435 — Accepted, Python3

# My thinking:
# There are n / 4 days: the odd-numbered days gain the heaviest pizza
# of their four, the even-numbered days gain the second-heaviest. Sort
# the pizzas. The counted pizzas must come from the top of the sorted
# order — an odd day spends one big pizza (its heaviest, counted) and
# three small ones as filler, while an even day spends two big pizzas
# (its heaviest, wasted, and its second-heaviest, counted) and two
# small ones as filler. So take the largest odd + 2 * even pizzas as
# the "top" group: the largest `odd` of them are the odd-day gains,
# and the remaining 2 * even, paired up from the top, give the even-day
# gains as the smaller member of each pair. The rest are filler and
# never counted. The total is the sum of those picked values.


class Solution:
    def maxWeight(self, pizzas: list[int]) -> int:
        pizzas.sort()
        n = len(pizzas)
        days = n // 4
        odd = (days + 1) // 2
        even = days // 2
        # Largest `odd` pizzas: the odd-day gains.
        total = sum(pizzas[n - odd:])
        # Next 2 * even largest, in ascending order, paired up from the
        # top; the smaller of each pair is an even-day gain.
        rest = pizzas[n - odd - 2 * even:n - odd]
        total += sum(rest[::2])
        return total
