// LeetCode 112. Path Sum — Easy
// https://leetcode.com/problems/path-sum/
// Submission 2213289701 — Accepted, TypeScript

// My thinking: Subtract each node's value from the target as I go down;
// a leaf wins exactly when the remaining target is zero.
function hasPathSum(root: TreeNode | null, targetSum: number): boolean {
    if (root === null) {
        return false;
    }
    if (root.left === null && root.right === null) {
        return root.val === targetSum;
    }
    const remaining = targetSum - root.val;
    return hasPathSum(root.left, remaining) || hasPathSum(root.right, remaining);
}
