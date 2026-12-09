// LeetCode 226. Invert Binary Tree — Easy
// https://leetcode.com/problems/invert-binary-tree/
// Submission 2213338454 — Accepted, TypeScript

// My thinking: Swap the left and right child of every node, recursing
// into both subtrees.
function invertTree(root: TreeNode | null): TreeNode | null {
    if (root === null) {
        return null;
    }
    const temp = root.left;
    root.left = invertTree(root.right);
    root.right = invertTree(temp);
    return root;
}
