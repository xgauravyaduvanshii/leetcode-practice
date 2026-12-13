// LeetCode 257. Binary Tree Paths — Easy
// https://leetcode.com/problems/binary-tree-paths/
// Submission 2213354021 — Accepted, TypeScript

// My thinking: Walk every root-to-leaf path with an explicit stack,
// carrying the path string along, and record the path whenever a leaf is
// reached.
function binaryTreePaths(root: TreeNode | null): string[] {
    const result: string[] = [];
    if (root === null) {
        return result;
    }
    const stack: [TreeNode, string][] = [[root, `${root.val}`]];
    while (stack.length > 0) {
        const [node, path] = stack.pop()!;
        if (node.left === null && node.right === null) {
            result.push(path);
        }
        if (node.right !== null) {
            stack.push([node.right, `${path}->${node.right.val}`]);
        }
        if (node.left !== null) {
            stack.push([node.left, `${path}->${node.left.val}`]);
        }
    }
    return result;
}
