# LeetCode 2101. Detonate the Maximum Bombs — Medium
# https://leetcode.com/problems/detonate-the-maximum-bombs/
# Submission 2211404419 — Accepted, Python3
#
# My thinking: I build a directed graph where bomb i reaches
# bomb j when j lies within i's blast radius, then run a DFS
# from every bomb and keep the largest reach.

from typing import List


class Solution:
    def maximumDetonation(self, bombs: List[List[int]]) -> int:
        n = len(bombs)
        graph = [[] for _ in range(n)]
        for i in range(n):
            xi, yi, ri = bombs[i]
            for j in range(n):
                if i == j:
                    continue
                xj, yj, rj = bombs[j]
                if (xi - xj) ** 2 + (yi - yj) ** 2 <= ri * ri:
                    graph[i].append(j)

        def dfs(start):
            stack = [start]
            seen = {start}
            while stack:
                node = stack.pop()
                for neighbor in graph[node]:
                    if neighbor not in seen:
                        seen.add(neighbor)
                        stack.append(neighbor)
            return len(seen)

        return max(dfs(i) for i in range(n))
