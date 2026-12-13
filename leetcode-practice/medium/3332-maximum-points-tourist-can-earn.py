# LeetCode 3332. Maximum Points Tourist Can Earn — Medium
# https://leetcode.com/problems/maximum-points-tourist-can-earn/
# Submission 2207117107 — Accepted, Python3

# My thinking:
# The only thing that matters at the end of a day is which city I am in,
# so I keep, for each city, the best score of any trip ending there. On
# day zero I may start in any city and stay, or start somewhere and move
# in on day zero, so each city starts with the better of those two. Each
# later day I either stay in the same city or arrive from any other city,
# taking the best of both. With n and k at most 200 the table is small;
# the travel scores are transposed once so the best arrival into each
# city is a single fast max over the previous day's row.

from operator import add
from typing import List


class Solution:
    def maxScore(self, n: int, k: int, stayScore: List[List[int]], travelScore: List[List[int]]) -> int:
        travel_in = list(zip(*travelScore))
        dp = [max(stayScore[0][c], max(travel_in[c])) for c in range(n)]
        for day in range(1, k):
            stay = stayScore[day]
            dp = [
                max(dp[c] + stay[c], max(map(add, dp, travel_in[c])))
                for c in range(n)
            ]
        return max(dp)
