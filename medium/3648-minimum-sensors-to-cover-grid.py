# LeetCode 3648. Minimum Sensors to Cover Grid — Medium
# https://leetcode.com/problems/minimum-sensors-to-cover-grid/
# Submission 2208020466 — Accepted, Python3 (917/917)
#
# My thinking: a sensor with range k covers every cell within
# Chebyshev distance k, which is a square of side 2k+1 centred
# on the sensor. Tiling the grid with such squares is optimal:
# each sensor covers at most 2k+1 rows and at most 2k+1 columns,
# so at least ceil(n / (2k+1)) sensors are needed along the rows
# and ceil(m / (2k+1)) along the columns, and placing them on a
# regular grid of that spacing achieves it. The answer is the
# product of the two, computed with integer ceiling division.
# O(1) time and space.
class Solution:
    def minSensors(self, n: int, m: int, k: int) -> int:
        side = 2 * k + 1
        return ((n + side - 1) // side) * ((m + side - 1) // side)
