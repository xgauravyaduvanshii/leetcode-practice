# LeetCode 4034. Minimum Bishop Moves to Reach Target — Medium
# https://leetcode.com/problems/minimum-bishop-moves-to-reach-target/
# Submission 2209304476 — Accepted, Python3
#
# My thinking: a bishop moves diagonally, so it changes its row
# and column by the same amount every move — the parity of row +
# column never changes, which means it stays on squares of its
# starting colour. Different parity between source and target
# means the target can never be reached: -1. If the two squares
# share a diagonal (same row - column, or same row + column),
# one move does it. Otherwise they have the same colour but no
# shared diagonal, and on an 8x8 board some square lies on a
# diagonal of each of them, so two moves always suffice.
class Solution:
    def minBishopMoves(self, source: list[int], target: list[int]) -> int:
        sr, sc = source
        tr, tc = target
        if (sr + sc) % 2 != (tr + tc) % 2:
            return -1
        if sr - sc == tr - tc or sr + sc == tr + tc:
            return 1
        return 2
