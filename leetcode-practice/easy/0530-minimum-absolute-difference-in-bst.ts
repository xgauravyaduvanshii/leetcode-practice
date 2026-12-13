// LeetCode 530. Minimum Absolute Difference in BST — Easy
// https://leetcode.com/problems/minimum-absolute-difference-in-bst/
// Submission 2213554419 — Accepted, TypeScript

// My thinking: An inorder walk of a BST visits the values in sorted
// order. So the smallest gap between any two values must be between two
// neighbours in that walk — I just compare each value with the one
// before it.
function getMinimumDifference(root: TreeNode | null): number {
    let prev: number | null = null;
    let minDiff = Infinity;
    const inorder = (node: TreeNode | null): void => {
        if (node === null) {
            return;
        }
        inorder(node.left);
        if (prev !== null) {
            minDiff = Math.min(minDiff, node.val - prev);
        }
        prev = node.val;
        inorder(node.right);
    };
    inorder(root);
    return minDiff;
}
