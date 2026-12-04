// LeetCode 3997. Count Dominant Nodes in a Binary Tree — Medium
// https://leetcode.com/problems/count-dominant-nodes-in-a-binary-tree/
// Submission 2209166061 — Accepted, Swift
//
// My thinking: a node is dominant when its value equals the maximum
// value in its whole subtree. A single postorder walk computes the
// subtree maximum for every node: the maximum at a node is the
// largest of its own value and the maxima of its two children (an
// empty child contributes -1, below every value). Whenever a node's
// value equals that maximum I count it.
/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     public var val: Int
 *     public var left: TreeNode?
 *     public var right: TreeNode?
 *     public init() { self.val = 0; self.left = nil; self.right = nil; }
 *     public init(_ val: Int) { self.val = val; self.left = nil; self.right = nil; }
 *     public init(_ val: Int, _ left: TreeNode?, _ right: TreeNode?) {
 *         self.val = val
 *         self.left = left
 *         self.right = right
 *     }
 * }
 */
class Solution {
    func countDominantNodes(_ root: TreeNode?) -> Int {
        var ans = 0
        // Postorder: a node is dominant when its value equals the maximum
        // value in its subtree.
        func dfs(_ node: TreeNode?) -> Int {
            guard let node = node else { return -1 }
            let mx = max(node.val, dfs(node.left), dfs(node.right))
            if node.val == mx {
                ans += 1
            }
            return mx
        }
        _ = dfs(root)
        return ans
    }
}
