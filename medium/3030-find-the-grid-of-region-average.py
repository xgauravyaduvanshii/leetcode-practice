# LeetCode 3030. Find the Grid of Region Average — Medium
# https://leetcode.com/problems/find-the-grid-of-region-average/
# Submission 2206382281 — Accepted, Python3
#
# My thinking: a region is a 3x3 window whose neighbouring pixels all
# differ by at most threshold. I slide that window over the whole
# image, and for every valid window I add its floored average to each
# of its nine cells and count the window for those cells. A cell's
# answer is then the floored average of the region averages covering
# it — or its own value when no region covers it. Note the rounding
# happens twice: once per region, once over the regions.

from typing import List


class Solution:
    def resultGrid(self, image: List[List[int]], threshold: int) -> List[List[int]]:
        m, n = len(image), len(image[0])
        sums = [[0] * n for _ in range(m)]
        cnts = [[0] * n for _ in range(m)]
        for i in range(m - 2):
            for j in range(n - 2):
                ok = True
                total = 0
                for r in range(i, i + 3):
                    for c in range(j, j + 3):
                        total += image[r][c]
                        if c < j + 2 and abs(image[r][c] - image[r][c + 1]) > threshold:
                            ok = False
                        if r < i + 2 and abs(image[r][c] - image[r + 1][c]) > threshold:
                            ok = False
                if not ok:
                    continue
                avg = total // 9
                for r in range(i, i + 3):
                    for c in range(j, j + 3):
                        sums[r][c] += avg
                        cnts[r][c] += 1
        return [
            [image[r][c] if cnts[r][c] == 0 else sums[r][c] // cnts[r][c] for c in range(n)]
            for r in range(m)
        ]
