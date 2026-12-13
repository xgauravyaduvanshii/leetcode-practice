// LeetCode 101. Symmetric Tree — Easy
// https://leetcode.com/problems/symmetric-tree/
// Submission 2213280845 — Accepted, TypeScript

// My thinking: A tree is symmetric when its left and right subtrees
// mirror each other — outer with outer, inner with inner.
function isSymmetric(root: TreeNode | null): boolean {
    const isMirror = (left: TreeNode | null, right: TreeNode | null): boolean => {
        if (left === null && right === null) {
            return true;
        }
        if (left === null || right === null || left.val !== right.val) {
            return false;
        }
        return isMirror(left.left, right.right) && isMirror(left.right, right.left);
    };
    return isMirror(root, root);
}
