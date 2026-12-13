# LeetCode 3531. Count Covered Buildings — Medium
# https://leetcode.com/problems/count-covered-buildings/
# Submission 2207685069 — Accepted, Python3 (634/634)
#
# My thinking: a building is covered when another building sits on
# each of its four sides — same row to the left and right, same
# column above and below. So for every row I only need the smallest
# and largest y, and for every column the smallest and largest x:
# a building at (x, y) is covered exactly when it lies strictly
# between its row's extremes and strictly between its column's
# extremes. Two passes over the buildings give both extremes, then
# one more pass counts the covered ones — O(buildings) time.
from typing import List


class Solution:
    def countCoveredBuildings(self, n: int, buildings: List[List[int]]) -> int:
        min_y = {}
        max_y = {}
        min_x = {}
        max_x = {}
        for x, y in buildings:
            if x in min_y:
                min_y[x] = min(min_y[x], y)
                max_y[x] = max(max_y[x], y)
            else:
                min_y[x] = max_y[x] = y
            if y in min_x:
                min_x[y] = min(min_x[y], x)
                max_x[y] = max(max_x[y], x)
            else:
                min_x[y] = max_x[y] = x
        ans = 0
        for x, y in buildings:
            if min_y[x] < y < max_y[x] and min_x[y] < x < max_x[y]:
                ans += 1
        return ans
