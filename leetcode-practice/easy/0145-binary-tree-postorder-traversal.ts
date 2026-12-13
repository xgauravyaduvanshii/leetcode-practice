// LeetCode 145. Binary Tree Postorder Traversal — Easy
// https://leetcode.com/problems/binary-tree-postorder-traversal/
// Submission 2213307589 — Accepted, TypeScript

// My thinking: Recurse left, recurse right, then visit the node; that
// order is the definition of postorder.
function postorderTraversal(root: TreeNode | null): number[] {
    const result: number[] = [];
    const visit = (node: TreeNode | null): void => {
        if (node === null) {
            return;
        }
        visit(node.left);
        visit(node.right);
        result.push(node.val);
    };
    visit(root);
    return result;
}
