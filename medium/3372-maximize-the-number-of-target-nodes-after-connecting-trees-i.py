# LeetCode 3372. Maximize the Number of Target Nodes After Connecting Trees I — Medium
# https://leetcode.com/problems/maximize-the-number-of-target-nodes-after-connecting-trees-i/
# Submission 2207260648 — Accepted, Python3 (817/817)

# My thinking:
# Connecting a node i of tree 1 to a node j of tree 2 adds one edge, so
# every tree-2 node within distance k - 1 of j becomes target to i (the
# connecting edge itself costs 1), on top of the tree-1 nodes already
# within distance k of i. The two parts are independent: the best j is
# the same for every i, so I count, for each node of each tree, how many
# nodes lie within a given distance (a plain breadth-first search cut
# off at the limit), take the largest count in tree 2 at limit k - 1,
# and add it to each tree-1 count at limit k. When k is 0 the second
# tree contributes nothing, since even the connecting edge is too far.
from collections import deque
from typing import List


class Solution:
    def maxTargetNodes(self, edges1: List[List[int]], edges2: List[List[int]], k: int) -> List[int]:
        def build(edges):
            n = len(edges) + 1
            adj = [[] for _ in range(n)]
            for a, b in edges:
                adj[a].append(b)
                adj[b].append(a)
            return adj

        def counts_within(adj, limit):
            # How many nodes lie within `limit` edges of each start node.
            out = []
            for s in range(len(adj)):
                if limit < 0:
                    out.append(0)
                    continue
                seen = {s}
                q = deque([s])
                dist = 0
                while q and dist < limit:
                    for _ in range(len(q)):
                        u = q.popleft()
                        for v in adj[u]:
                            if v not in seen:
                                seen.add(v)
                                q.append(v)
                    dist += 1
                out.append(len(seen))
            return out

        c1 = counts_within(build(edges1), k)
        c2 = counts_within(build(edges2), k - 1)
        best2 = max(c2) if c2 else 0
        return [c + best2 for c in c1]
