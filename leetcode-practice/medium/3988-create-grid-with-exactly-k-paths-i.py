# LeetCode 3988. Create Grid With Exactly K Paths I — Medium
# https://leetcode.com/problems/create-grid-with-exactly-k-paths-i/
# Submission 2209156746 — Accepted, Python3
#
# My thinking: the number of paths only depends on a small open
# block in the top-left corner, because everything after it is a
# single corridor that cannot add or split paths. For k == 1 the
# whole grid is just that corridor: the top row plus the right
# column. For k == 2 a 2x2 open block has exactly 2 paths. For
# k == 3 a 2x3 (or 3x2) open block has exactly 3 paths. For k == 4
# a 2x4 (or 4x2) block has 4 paths, and a 3x3 block with the two
# opposite corners blocked also has exactly 4. If the grid is too
# small for any of these shapes, or a single row or column cannot
# hold more than 1 path, the answer is empty. I build the block,
# then extend the corridor right along the block's bottom row and
# down the last column to the bottom-right corner.
class Solution:
    def createGrid(self, m: int, n: int, k: int) -> list[str]:
        # k == 1: a single corridor (top row, then right column) gives exactly 1 path.
        if k == 1:
            g = [['#'] * n for _ in range(m)]
            for j in range(n):
                g[0][j] = '.'
            for i in range(m):
                g[i][n - 1] = '.'
            return [''.join(row) for row in g]
        if m == 1 or n == 1:
            return []
        # Choose a small open block with exactly k paths from its top-left
        # corner to its bottom-right corner.
        if k == 2:
            gr, gc, blocked = 2, 2, set()
        elif k == 3:
            if n >= 3:
                gr, gc, blocked = 2, 3, set()
            elif m >= 3:
                gr, gc, blocked = 3, 2, set()
            else:
                return []
        else:  # k == 4
            if n >= 4:
                gr, gc, blocked = 2, 4, set()
            elif m >= 4:
                gr, gc, blocked = 4, 2, set()
            elif m >= 3 and n >= 3:
                gr, gc, blocked = 3, 3, {(0, 2), (2, 0)}
            else:
                return []
        g = [['#'] * n for _ in range(m)]
        for i in range(gr):
            for j in range(gc):
                if (i, j) not in blocked:
                    g[i][j] = '.'
        # Single corridor from the block's bottom-right cell to (m-1, n-1).
        i, j = gr - 1, gc - 1
        while j < n - 1:
            j += 1
            g[i][j] = '.'
        while i < m - 1:
            i += 1
            g[i][j] = '.'
        return [''.join(row) for row in g]
