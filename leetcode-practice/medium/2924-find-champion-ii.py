# LeetCode 2924. Find Champion II — Medium
# https://leetcode.com/problems/find-champion-ii/
# Submission 2206022457 — Accepted, Python3
#
# My thinking: a team that lost a match cannot be the champion, so
# I count in-degrees — the number of matches each team lost. The
# champion is the one team that never lost; if there is no such
# team, or more than one, there is no unique champion.
from typing import List


class Solution:
    def findChampion(self, n: int, edges: List[List[int]]) -> int:
        indegree = [0] * n
        for u, v in edges:
            indegree[v] += 1
        champions = [i for i in range(n) if indegree[i] == 0]
        return champions[0] if len(champions) == 1 else -1
