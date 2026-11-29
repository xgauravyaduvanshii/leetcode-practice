# LeetCode 2857. Count Pairs of Points With Distance k — Medium
# https://leetcode.com/problems/count-pairs-of-points-with-distance-k/
# Submission 2205450929 — Accepted, Python3
#
# My thinking: for two points the distance is
# (x1 xor x2) + (y1 xor y2), and it must equal k. So for a new
# point (x, y), the earlier point it pairs with must look like
# (x xor a, y xor (k - a)) for some a between 0 and k — the two
# xor parts have to add up to k. I try every split a, look up how
# many earlier points match in a hash map, then record this point.
# Each pair is counted once, when its later point arrives.
from typing import List


class Solution:
    def countPairs(self, coordinates: List[List[int]], k: int) -> int:
        seen = {}
        ans = 0
        get = seen.get
        for x, y in coordinates:
            for a in range(k + 1):
                ans += get((x ^ a, y ^ (k - a)), 0)
            key = (x, y)
            seen[key] = get(key, 0) + 1
        return ans
