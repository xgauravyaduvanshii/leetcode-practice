# LeetCode 2768. Number of Black Blocks — Medium
# https://leetcode.com/problems/number-of-black-blocks/
# Submission 2205257789 — Accepted, Python3
#
# My thinking: each black cell belongs to at most four 2x2
# blocks (one for each corner it can occupy), so count, per
# block top-left corner, how many of its cells are black.
# Blocks with no black cell are all the rest: total blocks
# minus the blocks that got counted.
class Solution:
    def countBlackBlocks(self, m: int, n: int, coordinates: list[list[int]]) -> list[int]:
        blocks = {}
        for x, y in coordinates:
            for dx, dy in ((-1, -1), (-1, 0), (0, -1), (0, 0)):
                bx, by = x + dx, y + dy
                if 0 <= bx < m - 1 and 0 <= by < n - 1:
                    blocks[(bx, by)] = blocks.get((bx, by), 0) + 1
        ans = [0] * 5
        ans[0] = (m - 1) * (n - 1) - len(blocks)
        for c in blocks.values():
            ans[c] += 1
        return ans
