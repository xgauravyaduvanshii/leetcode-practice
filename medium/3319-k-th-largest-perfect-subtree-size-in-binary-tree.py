# LeetCode 3319. K-th Largest Perfect Subtree Size in Binary Tree — Medium
# https://leetcode.com/problems/k-th-largest-perfect-subtree-size-in-binary-tree/
# Submission 2207107684 — Accepted, Python3

# My thinking:
# A subtree is perfect when both children are perfect and equally tall,
# so one post-order pass learns every node's height (or -1 when it is
# not perfect) and size. A leaf is perfect with height 1 and size 1; a
# node with two perfect children of the same height is perfect with
# size 1 + left size + right size. I collect the size of every perfect
# subtree, sort them from largest to smallest, and take the k-th, or
# -1 when there are fewer than k. The walk is iterative so a skewed
# tree of 2000 nodes cannot hit the recursion limit.

from typing import List, Optional


class Solution:
    def kthLargestPerfectSubtree(self, root: Optional["TreeNode"], k: int) -> int:
        sizes = []
        info = {}
        stack = [(root, False)]
        while stack:
            node, done = stack.pop()
            if node is None:
                continue
            if not done:
                stack.append((node, True))
                stack.append((node.left, False))
                stack.append((node.right, False))
                continue
            if node.left is None and node.right is None:
                info[id(node)] = (1, 1)
                sizes.append(1)
            elif node.left is not None and node.right is not None:
                lh, ls = info[id(node.left)]
                rh, rs = info[id(node.right)]
                if lh != -1 and lh == rh:
                    info[id(node)] = (lh + 1, 1 + ls + rs)
                    sizes.append(1 + ls + rs)
                else:
                    info[id(node)] = (-1, 0)
            else:
                info[id(node)] = (-1, 0)
        sizes.sort(reverse=True)
        return sizes[k - 1] if k <= len(sizes) else -1
