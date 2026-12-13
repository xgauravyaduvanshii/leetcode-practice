# LeetCode 3100. Water Bottles II — Medium
# https://leetcode.com/problems/water-bottles-ii/
# Submission 2206646865 — Accepted, Python3
#
# My thinking: drink the bottles we start with, then keep
# exchanging while we can afford it — each exchange costs the
# current price in empty bottles, hands back one full bottle
# (one more drunk, one more empty), and raises the price by one.
# The price only ever rises, so the greedy loop is forced: there
# is never a reason to hold empties back.


class Solution:
    def maxBottlesDrunk(self, numBottles: int, numExchange: int) -> int:
        drunk = numBottles
        empty = numBottles
        ex = numExchange
        while empty >= ex:
            empty -= ex
            drunk += 1
            empty += 1
            ex += 1
        return drunk
