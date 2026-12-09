// LeetCode 404. Sum of Left Leaves — Easy
// https://leetcode.com/problems/sum-of-left-leaves/
// Submission 2213403505 — Accepted, TypeScript

// My thinking: Traverse the tree and add a node's value only when it is a
// left child and a leaf, recursing into both children otherwise.
function sumOfLeftLeaves(root: TreeNode | null): number {
    const dfs = (node: TreeNode | null, isLeft: boolean): number => {
        if (node === null) {
            return 0;
        }
        if (node.left === null && node.right === null) {
            return isLeft ? node.val : 0;
        }
        return dfs(node.left, true) + dfs(node.right, false);
    };
    return dfs(root, false);
}
