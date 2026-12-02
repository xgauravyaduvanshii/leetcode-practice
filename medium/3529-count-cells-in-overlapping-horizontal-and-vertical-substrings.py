# LeetCode 3529. Count Cells in Overlapping Horizontal and Vertical Substrings — Medium
# https://leetcode.com/problems/count-cells-in-overlapping-horizontal-and-vertical-substrings/
# Submission 2207680292 — Accepted, Python3 (573/573)
#
# My thinking: flatten the grid two ways — row-major for the
# horizontal direction (a horizontal substring wraps from the end of
# one row to the start of the next, which is exactly the row-major
# string) and column-major for the vertical direction. Find every
# occurrence of the pattern in each flattened string, and mark the
# covered cells with a difference array instead of touching each cell
# of each occurrence: diff[start] += 1 and diff[start + len] -= 1,
# then one prefix-sum pass tells which positions are covered. A cell
# counts when it is covered in both flattenings — row-major index
# r * n + c and column-major index c * m + r. That keeps the whole
# thing O(m * n) instead of O(occurrences * pattern length).
class Solution:
    def countCells(self, grid: List[List[str]], pattern: str) -> int:
        m = len(grid)
        n = len(grid[0])
        L = len(pattern)

        h = "".join("".join(row) for row in grid)
        v = "".join(grid[r][c] for c in range(n) for r in range(m))

        def coverage(s):
            diff = [0] * (len(s) + 1)
            start = 0
            while True:
                p = s.find(pattern, start)
                if p == -1:
                    break
                diff[p] += 1
                diff[p + L] -= 1
                start = p + 1
            covered = [False] * len(s)
            cur = 0
            for i in range(len(s)):
                cur += diff[i]
                covered[i] = cur > 0
            return covered

        hcov = coverage(h)
        vcov = coverage(v)
        count = 0
        for c in range(n):
            for r in range(m):
                if hcov[r * n + c] and vcov[c * m + r]:
                    count += 1
        return count
