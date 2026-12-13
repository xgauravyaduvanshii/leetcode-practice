# LeetCode 4085. Find Root of a Colored Tree — Medium
# https://leetcode.com/problems/find-root-of-a-colored-tree/
# Submission 2209462047 — Accepted, Python3
#
# My thinking: rooting the tree orients every edge from parent to
# child, and the color pattern forces each edge to step to the next
# color in the R -> B -> W cycle, so an edge's direction is fixed by
# its endpoint colors — an edge joining equal colors already rules
# the whole instance out. The root is then the unique node with no
# incoming edge; it needs degree <= 2 (its children are all its
# neighbours), and every other node needs exactly one incoming edge.
# If there is not exactly one such root, or any node has two incoming
# edges, no root works.
class Solution:
    def findColoredRoot(self, edges: list[list[int]], colors: str) -> int:
        n = len(colors)
        indeg = [0] * n
        deg = [0] * n
        nxt = {'R': 'B', 'B': 'W', 'W': 'R'}
        for u, v in edges:
            deg[u] += 1
            deg[v] += 1
            cu, cv = colors[u], colors[v]
            if cu == cv:
                return -1
            if nxt[cu] == cv:
                indeg[v] += 1
            else:
                indeg[u] += 1
        roots = [i for i in range(n) if indeg[i] == 0]
        if len(roots) != 1:
            return -1
        r = roots[0]
        if deg[r] > 2:
            return -1
        if any(d > 1 for d in indeg):
            return -1
        return r
