// LeetCode 235. Lowest Common Ancestor of a Binary Search Tree — Easy
// https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/
// Submission 2213349677 — Accepted, TypeScript

// My thinking: In a binary search tree both targets on the same side mean
// the ancestor is deeper there, while a split (or a match) means the
// current node is the ancestor.
function lowestCommonAncestor(root: TreeNode | null, p: TreeNode | null, q: TreeNode | null): TreeNode | null {
    let current = root;
    while (current !== null) {
        if (p!.val < current.val && q!.val < current.val) {
            current = current.left;
        } else if (p!.val > current.val && q!.val > current.val) {
            current = current.right;
        } else {
            return current;
        }
    }
    return null;
}
