// LeetCode 108. Convert Sorted Array to Binary Search Tree — Easy
// https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/
// Submission 2213283922 — Accepted, TypeScript

// My thinking: The middle element is the root, so recurse on the left
// half and right half to build a height-balanced tree.
function sortedArrayToBST(nums: number[]): TreeNode | null {
    const build = (left: number, right: number): TreeNode | null => {
        if (left > right) {
            return null;
        }
        const mid = Math.floor((left + right) / 2);
        const node = new TreeNode(nums[mid]);
        node.left = build(left, mid - 1);
        node.right = build(mid + 1, right);
        return node;
    };
    return build(0, nums.length - 1);
}
