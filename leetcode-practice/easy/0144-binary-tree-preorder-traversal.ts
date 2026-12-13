// LeetCode 144. Binary Tree Preorder Traversal — Easy
// https://leetcode.com/problems/binary-tree-preorder-traversal/
// Submission 2213304508 — Accepted, TypeScript

// My thinking: Visit the node first, then recurse left, then right; that
// order is the definition of preorder.
function preorderTraversal(root: TreeNode | null): number[] {
    const result: number[] = [];
    const visit = (node: TreeNode | null): void => {
        if (node === null) {
            return;
        }
        result.push(node.val);
        visit(node.left);
        visit(node.right);
    };
    visit(root);
    return result;
}
