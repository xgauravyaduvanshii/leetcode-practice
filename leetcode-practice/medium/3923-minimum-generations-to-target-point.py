# LeetCode 3923. Minimum Generations to Target Point — Medium
# https://leetcode.com/problems/minimum-generations-to-target-point/
# Submission 2208903422 — Accepted, Python3 (949/949 testcases)
#
# My thinking: I simulate the generations one at a time. A pair of
# points that were both available before the previous generation was
# already combined when that generation was formed, so each new
# generation only needs pairs that involve at least one point from
# the previous generation — I pair every point of the last
# generation with every point known so far and keep the new floor
# midpoints. The first generation that contains the target is the
# answer, and if a generation adds no new point the target can never
# appear. Coordinates stay inside 0..6, so there are at most 343
# distinct points and the simulation always terminates.
from typing import List


class Solution:
    def minGenerations(self, points: List[List[int]], target: List[int]) -> int:
        target_t = (target[0], target[1], target[2])
        known = set()
        for p in points:
            known.add((p[0], p[1], p[2]))
        if target_t in known:
            return 0
        frontier = set(known)
        gen = 0
        while frontier:
            gen += 1
            new_points = set()
            for a in frontier:
                for b in known:
                    if a == b:
                        continue
                    c = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2, (a[2] + b[2]) // 2)
                    if c not in known:
                        new_points.add(c)
            if target_t in new_points:
                return gen
            known |= new_points
            frontier = new_points
        return -1
