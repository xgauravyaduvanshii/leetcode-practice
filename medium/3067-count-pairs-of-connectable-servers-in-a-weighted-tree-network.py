# LeetCode 3067. Count Pairs of Connectable Servers in a Weighted Tree Network — Medium
# https://leetcode.com/problems/count-pairs-of-connectable-servers-in-a-weighted-tree-network/
# Submission 2206406848 — Accepted, Python3
#
# My thinking: two servers are connectable through c exactly when
# they sit in different branches off c and both are at a distance
# from c divisible by signalSpeed. So for each server c I count,
# per neighbouring branch, how many servers in that branch are at a
# divisible distance (a plain DFS down the branch), and the pairs
# through c are the cross-branch products — (total^2 - sum of
# squares) / 2. The DFS is iterative so a long path cannot blow
# the recursion limit.

from typing import List


class Solution:
    def countPairsOfConnectableServers(self, edges: List[List[int]], signalSpeed: int) -> List[int]:
        n = len(edges) + 1
        g = [[] for _ in range(n)]
        for a, b, w in edges:
            g[a].append((b, w))
            g[b].append((a, w))

        def count_branch(start: int, parent: int, dist0: int) -> int:
            cnt = 0
            stack = [(start, parent, dist0)]
            while stack:
                u, p, d = stack.pop()
                if d % signalSpeed == 0:
                    cnt += 1
                for v, w in g[u]:
                    if v != p:
                        stack.append((v, u, d + w))
            return cnt

        ans = []
        for c in range(n):
            counts = [count_branch(v, c, w) for v, w in g[c]]
            total = sum(counts)
            ans.append((total * total - sum(x * x for x in counts)) // 2)
        return ans
