# LeetCode 4001. Aggregate Two Time Series — Medium
# https://leetcode.com/problems/aggregate-two-time-series/
# Submission 2209242513 — Accepted, Python3
#
# My thinking: a timestamp missing from one series takes the value
# of that series' next available timestamp, or 0 if there is none.
# Scanning the merged timestamps from largest to smallest lets me
# carry each series' latest seen value forward as exactly that
# "next available" value, so each summed value is just the two
# carried values added together.
class Solution:
    def aggregateTimeSeries(self, series1: list[list[int]], series2: list[list[int]]) -> list[list[int]]:
        timestamps = sorted({t for t, _ in series1} | {t for t, _ in series2})
        map1 = {t: v for t, v in series1}
        map2 = {t: v for t, v in series2}
        result = []
        value1 = 0
        value2 = 0
        for t in reversed(timestamps):
            if t in map1:
                value1 = map1[t]
            if t in map2:
                value2 = map2[t]
            result.append([t, value1 + value2])
        result.reverse()
        return result
