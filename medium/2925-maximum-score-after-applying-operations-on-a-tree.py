# LeetCode 2925. Maximum Score After Applying Operations on a Tree — Medium
# https://leetcode.com/problems/maximum-score-after-applying-operations-on-a-tree/
# Submission 2206027643 — Accepted, Python3
#
# My thinking: root the tree at 0 and work bottom-up. For each node
# I keep two numbers: sub[u], the sum of all values in u's subtree,
# and dp[u], the best score I can get from that subtree. A leaf
# scores 0 — there is nothing below it to earn from. For any other
# node I have two choices: take the node's own value and solve each
# child on its own (values[u] + sum of dp[child]), or give up the
# node's value and take every child's whole subtree sum instead
# (sum of sub[child]). I keep the better of the two.
from typing import List


class Solution:
    def maximumScoreAfterOperations(self, edges: List[List[int]], values: List[int]) -> int:
        n = len(values)
        graph = [[] for _ in range(n)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        parent = [-1] * n
        order = [0]
        parent[0] = -2
        for u in order:
            for v in graph[u]:
                if v != parent[u]:
                    parent[v] = u
                    order.append(v)
        dp = [0] * n
        sub = [0] * n
        for u in reversed(order):
            total = values[u]
            dp_sum = 0
            sub_sum = 0
            is_leaf = True
            for v in graph[u]:
                if v == parent[u]:
                    continue
                is_leaf = False
                dp_sum += dp[v]
                sub_sum += sub[v]
            total += sub_sum
            sub[u] = total
            if is_leaf:
                dp[u] = 0
            else:
                dp[u] = max(values[u] + dp_sum, sub_sum)
        return dp[0]
