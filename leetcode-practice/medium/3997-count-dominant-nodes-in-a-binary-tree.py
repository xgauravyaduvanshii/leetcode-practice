# LeetCode 3997. Count Dominant Nodes in a Binary Tree — Medium
# https://leetcode.com/problems/count-dominant-nodes-in-a-binary-tree/
# Submission 2209164766 — Accepted, Python3
#
# My thinking: a node is dominant when its value equals the maximum
# value in its whole subtree. A single postorder walk computes the
# subtree maximum for every node: the maximum at a node is the
# largest of its own value and the maxima of its two children (an
# empty child contributes -1, below every value). Whenever a node's
# value equals that maximum I count it.
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countDominantNodes(self, root: TreeNode | None) -> int:
        # Postorder: a node is dominant when its value equals the maximum
        # value in its subtree.
        def dfs(node):
            if node is None:
                return -1
            mx = max(node.val, dfs(node.left), dfs(node.right))
            if node.val == mx:
                self.ans += 1
            return mx

        self.ans = 0
        dfs(root)
        return self.ans
