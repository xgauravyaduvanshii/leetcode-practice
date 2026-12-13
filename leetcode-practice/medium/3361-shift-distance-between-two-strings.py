# LeetCode 3361. Shift Distance Between Two Strings — Medium
# https://leetcode.com/problems/shift-distance-between-two-strings/
# Submission 2207239878 — Accepted, Python3

# My thinking:
# Each position is independent: turning s[i] into t[i] never affects
# any other position, so I price each position on its own and add the
# cheapest choices up. From a letter I can walk forward (each step from
# letter j costs nextCost[j]) or backward (each step from letter j costs
# previousCost[j]), wrapping around the alphabet, and I take the cheaper
# of the two walks. To price a walk in constant time I build prefix sums
# over the two cost arrays doubled to length 52, so any run of up to 25
# steps starting at any letter is one subtraction.

from typing import List


class Solution:
    def shiftDistance(self, s: str, t: str, nextCost: List[int], previousCost: List[int]) -> int:
        # Prefix sums over the doubled cost arrays: pref[i] holds the
        # cost of the first i steps starting from 'a', wrapping around.
        next_pref = [0] * 53
        prev_pref = [0] * 53
        for i in range(52):
            next_pref[i + 1] = next_pref[i] + nextCost[i % 26]
            prev_pref[i + 1] = prev_pref[i] + previousCost[i % 26]
        total = 0
        for a, b in zip(s, t):
            x, y = ord(a) - 97, ord(b) - 97
            # Forward walk: y - x steps, stepping from x, x+1, ...
            fwd = (y - x) % 26
            fwd_cost = next_pref[x + fwd] - next_pref[x]
            # Backward walk: x - y steps, stepping from x, x-1, ...
            # (read from the doubled array at offset +26 so the
            # window never runs off the front of the prefix sums).
            bwd = (x - y) % 26
            bwd_cost = prev_pref[x + 27] - prev_pref[x + 27 - bwd]
            total += min(fwd_cost, bwd_cost)
        return total
