# LeetCode 3652. Best Time to Buy and Sell Stock using Strategy — Medium
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock-using-strategy/
# Submission 2208034096 — Accepted, Python3 (976/976)
#
# My thinking: the base profit is the sum of strategy[i] *
# prices[i] over all days, and the modification is optional, so
# the answer is at least the base profit. For any length-k
# window, the modification sets its first k/2 entries to 0
# (hold) and its last k/2 entries to 1 (sell). With prefix sums
# of prices and of strategy[i] * prices[i], the candidate profit
# for a window is the base profit, minus the window's original
# strategy-weighted sum, plus the sum of prices over the
# window's second half (the part that becomes 1s; the first
# half contributes 0). I evaluate every window in O(1) each
# and take the best candidate against the unmodified base.
# O(n) time, O(n) extra space for the prefix sums.
class Solution:
    def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        n = len(prices)
        pref_price = [0] * (n + 1)
        pref_weighted = [0] * (n + 1)
        for i in range(n):
            pref_price[i + 1] = pref_price[i] + prices[i]
            pref_weighted[i + 1] = pref_weighted[i] + strategy[i] * prices[i]
        base = pref_weighted[n]
        best = base
        half = k // 2
        for i in range(n - k + 1):
            original = pref_weighted[i + k] - pref_weighted[i]
            second_half = pref_price[i + k] - pref_price[i + half]
            best = max(best, base - original + second_half)
        return best
