// LeetCode 104. Maximum Depth of Binary Tree — Easy
// https://leetcode.com/problems/maximum-depth-of-binary-tree/
// Submission 2213282308 — Accepted, TypeScript

// My thinking: The depth of a tree is one plus the deeper of its two
// subtrees; an empty tree has depth zero.
function maxDepth(root: TreeNode | null): number {
    if (root === null) {
        return 0;
    }
    return 1 + Math.max(maxDepth(root.left), maxDepth(root.right));
}
