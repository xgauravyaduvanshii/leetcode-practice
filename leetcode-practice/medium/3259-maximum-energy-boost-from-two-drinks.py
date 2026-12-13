# LeetCode 3259. Maximum Energy Boost From Two Drinks — Medium
# https://leetcode.com/problems/maximum-energy-boost-from-two-drinks/
# Submission 2206962095 — Accepted, Python3

# My thinking:
# At each hour I only need to know the best total ending with drink A and the
# best total ending with drink B. Staying on the same drink just adds this
# hour's boost to the previous hour's total; switching costs one hour, so a
# switch into A at hour i can only come from B at hour i - 2 (with hour i - 1
# spent cleansing). I keep the last two hours of both totals and roll them
# forward; the answer is the better of the two totals at the last hour.

from typing import List


class Solution:
    def maxEnergyBoost(self, energyDrinkA: List[int], energyDrinkB: List[int]) -> int:
        # Best totals ending at hour 0, then hour 1.
        da = energyDrinkA[0]
        db = energyDrinkB[0]
        da_prev, db_prev = da, db
        da = energyDrinkA[0] + energyDrinkA[1]
        db = energyDrinkB[0] + energyDrinkB[1]
        for i in range(2, len(energyDrinkA)):
            nd_a = energyDrinkA[i] + max(da, db_prev)
            nd_b = energyDrinkB[i] + max(db, da_prev)
            da_prev, db_prev = da, db
            da, db = nd_a, nd_b
        return max(da, db)
