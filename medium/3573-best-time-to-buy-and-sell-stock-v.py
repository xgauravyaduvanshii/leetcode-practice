# LeetCode 3573. Best Time to Buy and Sell Stock V — Medium
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock-v/
# Submission 2207827202 — Accepted, Python3 (777/777)
#
# My thinking: dp[t][i] is the best profit using at most t
# transactions over the first i+1 days. A transaction that closes
# on day i is either a normal sale (buy on some earlier day j:
# prices[i] - prices[j]) or a short buy-back (sell on day j:
# prices[j] - prices[i]), stacked on the best profit with one
# fewer transaction through day j-1 — the previous transaction
# must end before day j, since the same day cannot both close one
# transaction and open the next. Two running maxima track the best
# buy entry (dp[t-1][j-1] - prices[j]) and the best short entry
# (dp[t-1][j-1] + prices[j]) seen so far, so each transaction layer
# costs one linear pass: O(k*n) time, O(n) space.
from typing import List


class Solution:
    def maximumProfit(self, prices: List[int], k: int) -> int:
        n = len(prices)
        prev = [0] * n
        for _ in range(k):
            curr = [0] * n
            # j = 0 entries: dp[t-1][-1] is 0 (no days used yet).
            best_buy = -prices[0]
            best_short = prices[0]
            for i in range(1, n):
                curr[i] = max(curr[i - 1],
                              prices[i] + best_buy,
                              -prices[i] + best_short)
                best_buy = max(best_buy, prev[i - 1] - prices[i])
                best_short = max(best_short, prev[i - 1] + prices[i])
            prev = curr
        return prev[-1]
