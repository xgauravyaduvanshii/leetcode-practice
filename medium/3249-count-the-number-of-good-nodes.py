# LeetCode 3249. Count the Number of Good Nodes — Medium
# https://leetcode.com/problems/count-the-number-of-good-nodes/
# Submission 2206949848 — Accepted, Python3
#
# My thinking: root the tree at 0 with a stack, then work the
# nodes bottom-up so every child's subtree size is known before
# its parent. A node is good when all of its children's subtree
# sizes agree — a leaf has no children, so it is good too. I use
# an explicit order list instead of recursion because the tree
# can be 10^5 deep.

from typing import List


class Solution:
    def countGoodNodes(self, edges: List[List[int]]) -> int:
        n = len(edges) + 1
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        parent = [-1] * n
        parent[0] = -2
        order = [0]
        for x in order:
            for y in adj[x]:
                if parent[y] == -1:
                    parent[y] = x
                    order.append(y)
        size = [1] * n
        good = 0
        for x in reversed(order):
            child_size = -1
            ok = True
            for y in adj[x]:
                if parent[y] == x:
                    if child_size == -1:
                        child_size = size[y]
                    elif size[y] != child_size:
                        ok = False
                    size[x] += size[y]
            if ok:
                good += 1
        return good
