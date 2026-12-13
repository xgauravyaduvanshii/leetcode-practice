# LeetCode 3933. Largest Local Values in a Matrix II — Medium
# https://leetcode.com/problems/largest-local-values-in-a-matrix-ii/
# Submission 2208910207 — Accepted, Python3 (706/706 testcases)
#
# My thinking: a cell with value x is a local maximum exactly when
# no cell with a value greater than x sits inside its square of
# Chebyshev radius x, apart from the square's four corner cells,
# which the statement tells me to ignore. For each distinct value
# x I build one 2D prefix sum over the cells holding a value
# greater than x, which lets me count such cells inside any square
# in constant time; I then subtract any of the four corners that
# hold a value greater than x, and the cell is a local maximum
# when nothing is left. I only test the cells that actually hold
# the value x, and building each prefix sum with accumulate keeps
# the whole thing fast: one prefix sum per distinct value, and one
# constant-time query per non-zero cell.
from itertools import accumulate


class Solution:
    def countLocalMaximums(self, matrix: list[list[int]]) -> int:
        n = len(matrix)
        m = len(matrix[0])
        positions: dict[int, list[tuple[int, int]]] = {}
        for i, row in enumerate(matrix):
            for j, v in enumerate(row):
                if v:
                    positions.setdefault(v, []).append((i, j))
        ans = 0
        for x, cells in positions.items():
            # 2D prefix sum of cells with value greater than x.
            ps = [[0] * (m + 1)]
            for row in matrix:
                ps.append([0] + list(accumulate(1 if v > x else 0 for v in row)))
            ps = [list(accumulate(col)) for col in zip(*ps)]
            ps = [list(row) for row in zip(*ps)]
            for i, j in cells:
                r1 = max(0, i - x)
                r2 = min(n - 1, i + x)
                c1 = max(0, j - x)
                c2 = min(m - 1, j + x)
                greater = ps[r2 + 1][c2 + 1] - ps[r1][c2 + 1] - ps[r2 + 1][c1] + ps[r1][c1]
                # The four corner cells of the square are ignored.
                for rr, cc in ((i - x, j - x), (i - x, j + x),
                               (i + x, j - x), (i + x, j + x)):
                    if 0 <= rr < n and 0 <= cc < m and matrix[rr][cc] > x:
                        greater -= 1
                if greater == 0:
                    ans += 1
        return ans
