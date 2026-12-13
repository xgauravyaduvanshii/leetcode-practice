# LeetCode 3552. Grid Teleportation Traversal — Medium
# https://leetcode.com/problems/grid-teleportation-traversal/
# Submission 2207708365 — Accepted, Python3 (608/608)
#
# My thinking: steps cost 1 and a teleport costs 0, so this is a
# 0-1 BFS over the cells. Walking to a neighbour costs one more
# move, while stepping on a portal letter lets me jump to every
# other cell with that letter for free. Each letter may be used
# only once, and the first time any cell of a letter is reached
# is already at the smallest possible distance for that letter —
# the deque pops in nondecreasing distance order — so I clear
# the letter's list the first time I use it and never look at it
# again. The first time the target cell is popped, its distance
# is the answer; an empty deque means it is unreachable.
from collections import deque
from typing import List


class Solution:
    def minMoves(self, matrix: List[str]) -> int:
        m = len(matrix)
        n = len(matrix[0])
        portals = {}
        for r in range(m):
            for c in range(n):
                ch = matrix[r][c]
                if ch.isalpha():
                    portals.setdefault(ch, []).append((r, c))
        INF = 10 ** 18
        dist = [[INF] * n for _ in range(m)]
        dist[0][0] = 0
        dq = deque([(0, 0)])
        used = set()
        while dq:
            r, c = dq.popleft()
            d = dist[r][c]
            if r == m - 1 and c == n - 1:
                return d
            ch = matrix[r][c]
            if ch.isalpha() and ch not in used:
                used.add(ch)
                for pr, pc in portals[ch]:
                    if d < dist[pr][pc]:
                        dist[pr][pc] = d
                        dq.appendleft((pr, pc))
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and matrix[nr][nc] != '#':
                    if d + 1 < dist[nr][nc]:
                        dist[nr][nc] = d + 1
                        dq.append((nr, nc))
        return -1
