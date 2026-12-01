# LeetCode 3243. Shortest Distance After Road Addition Queries I — Medium
# https://leetcode.com/problems/shortest-distance-after-road-addition-queries-i/
# Submission 2206948203 — Accepted, Python3
#
# My thinking: n and the query count are both at most 500, so
# after each new road I just run a plain BFS from city 0 — the
# graph only grows, and a fresh BFS per query is easily fast
# enough. Each answer is the BFS distance to city n - 1.

from collections import deque
from typing import List


class Solution:
    def shortestDistanceAfterQueries(self, n: int, queries: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(n)]
        for i in range(n - 1):
            adj[i].append(i + 1)
        ans = []
        for u, v in queries:
            adj[u].append(v)
            dist = [-1] * n
            dist[0] = 0
            q = deque([0])
            while q:
                x = q.popleft()
                if x == n - 1:
                    break
                for y in adj[x]:
                    if dist[y] == -1:
                        dist[y] = dist[x] + 1
                        q.append(y)
            ans.append(dist[n - 1])
        return ans
