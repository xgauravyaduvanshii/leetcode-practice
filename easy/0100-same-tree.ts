// LeetCode 100. Same Tree — Easy
// https://leetcode.com/problems/same-tree/
// Submission 2213279719 — Accepted, TypeScript

// My thinking: Two trees match when both nodes are null, or both exist
// with equal values and matching left and right subtrees.
function isSameTree(p: TreeNode | null, q: TreeNode | null): boolean {
    if (p === null && q === null) {
        return true;
    }
    if (p === null || q === null || p.val !== q.val) {
        return false;
    }
    return isSameTree(p.left, q.left) && isSameTree(p.right, q.right);
}
