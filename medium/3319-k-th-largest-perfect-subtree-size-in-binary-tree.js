// LeetCode 3319. K-th Largest Perfect Subtree Size in Binary Tree — Medium
// https://leetcode.com/problems/k-th-largest-perfect-subtree-size-in-binary-tree/
// Submission 2207108160 — Accepted, JavaScript
//
// My thinking: a subtree is perfect when both children are perfect and
// equally tall, so one post-order pass learns every node's height (or
// -1 when it is not perfect) and size. A leaf is perfect with height 1
// and size 1; a node with two perfect children of the same height is
// perfect with size 1 + left size + right size. I collect the size of
// every perfect subtree, sort them from largest to smallest, and take
// the k-th, or -1 when there are fewer than k.

/**
 * Definition for a binary tree node.
 * function TreeNode(val, left, right) {
 *     this.val = (val===undefined ? 0 : val)
 *     this.left = (left===undefined ? null : left)
 *     this.right = (right===undefined ? null : right)
 * }
 */
/**
 * @param {TreeNode} root
 * @param {number} k
 * @return {number}
 */
var kthLargestPerfectSubtree = function(root, k) {
    const sizes = [];
    const dfs = (node) => {
        if (!node) return [0, 0];
        if (!node.left && !node.right) {
            sizes.push(1);
            return [1, 1];
        }
        if (!node.left || !node.right) return [-1, 0];
        const [lh, ls] = dfs(node.left);
        const [rh, rs] = dfs(node.right);
        if (lh !== -1 && lh === rh) {
            sizes.push(1 + ls + rs);
            return [lh + 1, 1 + ls + rs];
        }
        return [-1, 0];
    };
    dfs(root);
    sizes.sort((a, b) => b - a);
    return k <= sizes.length ? sizes[k - 1] : -1;
};
