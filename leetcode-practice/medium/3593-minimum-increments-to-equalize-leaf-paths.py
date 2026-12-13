# LeetCode 3593. Minimum Increments to Equalize Leaf Paths — Medium
# https://leetcode.com/problems/minimum-increments-to-equalize-leaf-paths/
# Submission 2207853025 — Accepted, Python3 (558/558)
#
# My thinking: root the tree at 0 and work bottom-up. For a node u,
# down[u] is the largest root-to-leaf path sum inside u's subtree:
# cost[u] plus the largest child down, or just cost[u] for a leaf.
# Every leaf path through u must end up equal to down[u], so each
# child whose down is below the largest sibling down has to be
# raised by the gap — and the only node that lies on every leaf
# path of that child's subtree is the child itself, so raising the
# child counts exactly one node, however big the gap is. Raising a
# deeper node would miss some leaves, and raising u itself would
# lift the largest child too. I sum one per deficient child over
# all nodes. O(n) time, O(n) space.
from typing import List


class Solution:
    def minIncrease(self, n: int, edges: List[List[int]], cost: List[int]) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        ans = 0

        def dfs(u: int, parent: int) -> int:
            nonlocal ans
            child_down = []
            for v in adj[u]:
                if v != parent:
                    child_down.append(dfs(v, u))
            if not child_down:
                return cost[u]
            top = max(child_down)
            for d in child_down:
                if d < top:
                    ans += 1
            return cost[u] + top

        dfs(0, -1)
        return ans
