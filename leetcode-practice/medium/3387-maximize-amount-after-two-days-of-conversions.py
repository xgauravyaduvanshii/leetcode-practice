# LeetCode 3387. Maximize Amount After Two Days of Conversions — Medium
# https://leetcode.com/problems/maximize-amount-after-two-days-of-conversions/
# Submission 2207277381 — Accepted, Python3
#
# My thinking: the two days are independent except for the currency I hold
# overnight. On each day the rates never contradict each other, so the best
# amount of any currency I can hold is just the best path through that day's
# conversion graph — I relax every edge until nothing improves
# (Bellman-Ford style, with the reverse edge at 1 / rate). On day 1 I start
# with 1.0 of the initial currency and record the best amount of every
# currency. On day 2 the best rate back to the initial currency from some
# currency c is 1 over the best day-2 amount of c, so the best final amount
# through c is day1[c] / day2[c]. I take the best over all currencies,
# including just holding the initial currency itself (which gives 1.0).

from typing import List


class Solution:
    def maxAmount(self, initialCurrency: str, pairs1: List[List[str]], rates1: List[float], pairs2: List[List[str]], rates2: List[float]) -> float:
        def best_from_start(pairs, rates):
            # Best amount of every currency reachable from 1.0 initialCurrency
            # using this day's rates (each pair usable in both directions).
            adj = {}
            for (a, b), r in zip(pairs, rates):
                adj.setdefault(a, []).append((b, r))
                adj.setdefault(b, []).append((a, 1.0 / r))
            best = {initialCurrency: 1.0}
            # No arbitrage cycle exists (rates are consistent), so relaxing
            # until nothing changes settles every currency.
            for _ in range(len(adj)):
                changed = False
                for a, edges in adj.items():
                    if a not in best:
                        continue
                    for b, r in edges:
                        value = best[a] * r
                        if value > best.get(b, 0.0):
                            best[b] = value
                            changed = True
                if not changed:
                    break
            return best

        day1 = best_from_start(pairs1, rates1)
        day2 = best_from_start(pairs2, rates2)
        answer = 1.0
        for currency, amount in day1.items():
            if currency in day2 and day2[currency] > 0:
                answer = max(answer, amount / day2[currency])
        return answer
