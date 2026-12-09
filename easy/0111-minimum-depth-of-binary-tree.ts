// LeetCode 111. Minimum Depth of Binary Tree — Easy
// https://leetcode.com/problems/minimum-depth-of-binary-tree/
// Submission 2213288462 — Accepted, TypeScript

// My thinking: The shortest root-to-leaf path; a missing child must not
// count as depth zero, so a one-child node takes the depth of its
// existing child.
function minDepth(root: TreeNode | null): number {
    if (root === null) {
        return 0;
    }
    if (root.left === null) {
        return 1 + minDepth(root.right);
    }
    if (root.right === null) {
        return 1 + minDepth(root.left);
    }
    return 1 + Math.min(minDepth(root.left), minDepth(root.right));
}
