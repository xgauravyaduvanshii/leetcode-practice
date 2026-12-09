// LeetCode 501. Find Mode in Binary Search Tree — Easy
// https://leetcode.com/problems/find-mode-in-binary-search-tree/
// Submission 2213438543 — Accepted, TypeScript

// My thinking: An inorder walk visits values in sorted order, so count
// each run of equal values and keep every value whose run length ties the
// longest seen.
function findMode(root: TreeNode | null): number[] {
    const modes: number[] = [];
    let prev: number | null = null;
    let count = 0;
    let best = 0;
    const inorder = (node: TreeNode | null): void => {
        if (node === null) {
            return;
        }
        inorder(node.left);
        if (node.val === prev) {
            count++;
        } else {
            prev = node.val;
            count = 1;
        }
        if (count > best) {
            best = count;
            modes.length = 0;
            modes.push(node.val);
        } else if (count === best) {
            modes.push(node.val);
        }
        inorder(node.right);
    };
    inorder(root);
    return modes;
}
