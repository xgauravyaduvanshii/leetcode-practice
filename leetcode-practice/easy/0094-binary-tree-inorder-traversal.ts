// LeetCode 94. Binary Tree Inorder Traversal — Easy
// https://leetcode.com/problems/binary-tree-inorder-traversal/
// Submission 2213276035 — Accepted, TypeScript

// My thinking: Recurse left, visit the node, recurse right; that order
// is the definition of inorder.
function inorderTraversal(root: TreeNode | null): number[] {
    const result: number[] = [];
    const visit = (node: TreeNode | null): void => {
        if (node === null) {
            return;
        }
        visit(node.left);
        result.push(node.val);
        visit(node.right);
    };
    visit(root);
    return result;
}
