# LeetCode 4112. Maximize Score After Zeroing Subtrees — Medium
# https://leetcode.com/problems/maximize-score-after-zeroing-subtrees/
# Submission 2209504031 — Accepted, Python3
#
# My thinking: I process the tree bottom-up. A leaf keeps its score.
# For an internal node, its value is its own score plus the best
# values of its children — except that one child subtree may (op 0)
# or must (op 1) be zeroed, and the best choice is always the child
# with the smallest value: zeroing it is forced when op is 1, and
# worth it when op is 0 exactly when that smallest value is negative.
class Solution:
    def maxScore(self, parent: list[int], op: list[int], score: list[int]) -> int:
        n = len(parent)
        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[parent[i]].append(i)
        order = []
        stack = [0]
        while stack:
            u = stack.pop()
            order.append(u)
            for v in children[u]:
                stack.append(v)
        dp = [0] * n
        for u in reversed(order):
            if not children[u]:
                dp[u] = score[u]
            else:
                total = score[u] + sum(dp[v] for v in children[u])
                mn = min(dp[v] for v in children[u])
                if op[u] == 1 or mn < 0:
                    total -= mn
                dp[u] = total
        return dp[0]
