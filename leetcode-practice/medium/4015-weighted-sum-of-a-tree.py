# LeetCode 4015. Weighted Sum of a Tree — Medium
# https://leetcode.com/problems/weighted-sum-of-a-tree/
# Submission 2209272270 — Accepted, Python3
#
# My thinking: the weight of a node is nums[i] * (h - depth[i] + 1),
# where depth counts nodes from the root (root depth 1) and h is the
# maximum depth. So I just need every node's depth: build the
# children lists from parent, then walk down from the root in BFS
# order, setting each child's depth to its parent's depth + 1. The
# height is the largest depth, and the answer is the sum of
# nums[i] * (h - depth[i] + 1) over all nodes.
class Solution:
    def weightedSum(self, parent: list[int], nums: list[int]) -> int:
        n = len(parent)
        children = [[] for _ in range(n)]
        for i in range(1, n): children[parent[i]].append(i)
        depth = [0] * n
        depth[0] = 1
        order = [0]
        i = 0
        while i < len(order): u = order[i]; i += 1; [depth.__setitem__(v, depth[u] + 1) for v in children[u]]; order.extend(children[u])
        h = max(depth)
        return sum(nums[i] * (h - depth[i] + 1) for i in range(n))
