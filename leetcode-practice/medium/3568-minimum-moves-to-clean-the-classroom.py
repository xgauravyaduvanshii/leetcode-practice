# LeetCode 3568. Minimum Moves to Clean the Classroom — Medium
# https://leetcode.com/problems/minimum-moves-to-clean-the-classroom/
# Submission 2207820557 — Accepted, Python3 (799/799)
#
# My thinking: BFS over (row, column, litter-mask, energy).
# Moving costs 1 energy, landing on 'R' refills it to full,
# and landing on 'L' sets that litter bit. BFS pops states in
# increasing move order, so the first state popped with every
# litter bit set is the minimum number of moves. I prune with
# the best energy ever seen at each (row, column, mask): a
# state holding no more energy than an earlier visit to the
# same spot with the same mask can never do better, so it is
# dropped. A state with 0 energy left is stuck unless it is
# standing on 'R' — but arriving on 'R' already refilled it,
# so 0 energy always means stuck.
from collections import deque
from typing import List


class Solution:
    def minMoves(self, classroom: List[str], energy: int) -> int:
        m = len(classroom)
        n = len(classroom[0])
        litter = {}
        start = None
        for r in range(m):
            for c in range(n):
                if classroom[r][c] == "L":
                    litter[(r, c)] = len(litter)
                elif classroom[r][c] == "S":
                    start = (r, c)
        full = (1 << len(litter)) - 1
        if full == 0:
            return 0
        best = {}
        queue = deque()
        queue.append((start[0], start[1], 0, energy, 0))
        best[(start[0], start[1], 0)] = energy
        while queue:
            r, c, mask, left, moves = queue.popleft()
            if mask == full:
                return moves
            if left == 0:
                continue
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if not (0 <= nr < m and 0 <= nc < n):
                    continue
                cell = classroom[nr][nc]
                if cell == "X":
                    continue
                nmask = mask
                if cell == "L":
                    nmask |= 1 << litter[(nr, nc)]
                nleft = energy if cell == "R" else left - 1
                key = (nr, nc, nmask)
                if nleft <= best.get(key, -1):
                    continue
                best[key] = nleft
                queue.append((nr, nc, nmask, nleft, moves + 1))
        return -1
