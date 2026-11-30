# LeetCode 3001. Minimum Moves to Capture The Queen — Medium
# https://leetcode.com/problems/minimum-moves-to-capture-the-queen/
# Submission 2206283723 — Accepted, Python3
#
# My thinking: the answer is 1 or 2 — either the rook or the
# bishop takes the queen at once, or one of them moves once to set
# up the capture. The rook takes in one move when it shares the
# queen's row or column and the bishop is not standing between
# them. The bishop takes in one move when it shares a diagonal
# with the queen and the rook is not standing between them on that
# diagonal. Otherwise one preparatory move always suffices, so the
# answer is 2.

class Solution:
    def minMovesToCaptureTheQueen(self, a: int, b: int, c: int, d: int, e: int, f: int) -> int:
        rook = (a == e and not (c == a and min(b, f) < d < max(b, f))) or (b == f and not (d == b and min(a, e) < c < max(a, e)))
        bishop = abs(c - e) == abs(d - f) and not (min(c, e) <= a <= max(c, e) and min(d, f) <= b <= max(d, f) and abs(a - e) == abs(b - f))
        return 1 if rook or bishop else 2
