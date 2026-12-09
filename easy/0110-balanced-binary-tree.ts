// LeetCode 110. Balanced Binary Tree — Easy
// https://leetcode.com/problems/balanced-binary-tree/
// Submission 2213287136 — Accepted, TypeScript

// My thinking: A helper returns the height, or -1 as soon as any subtree
// is unbalanced, so one pass checks everything.
function isBalanced(root: TreeNode | null): boolean {
    const height = (node: TreeNode | null): number => {
        if (node === null) {
            return 0;
        }
        const leftHeight = height(node.left);
        if (leftHeight === -1) {
            return -1;
        }
        const rightHeight = height(node.right);
        if (rightHeight === -1) {
            return -1;
        }
        if (Math.abs(leftHeight - rightHeight) > 1) {
            return -1;
        }
        return 1 + Math.max(leftHeight, rightHeight);
    };
    return height(root) !== -1;
}
