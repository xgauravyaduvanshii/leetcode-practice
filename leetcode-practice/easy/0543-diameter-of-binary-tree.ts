// LeetCode 543. Diameter of Binary Tree — Easy
// https://leetcode.com/problems/diameter-of-binary-tree/
// Submission 2213556017 — Accepted, TypeScript

// My thinking: The diameter is the longest path between any two nodes,
// and it passes through some node with its left depth on one side and
// its right depth on the other. So as I compute the depth of each node,
// I check left + right and remember the biggest one I see.
function diameterOfBinaryTree(root: TreeNode | null): number {
    let diameter = 0;
    const depth = (node: TreeNode | null): number => {
        if (node === null) {
            return 0;
        }
        const left = depth(node.left);
        const right = depth(node.right);
        diameter = Math.max(diameter, left + right);
        return 1 + Math.max(left, right);
    };
    depth(root);
    return diameter;
}
