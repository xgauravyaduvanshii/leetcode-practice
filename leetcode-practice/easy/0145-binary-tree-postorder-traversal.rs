// LeetCode 145. Binary Tree Postorder Traversal — Easy
// https://leetcode.com/problems/binary-tree-postorder-traversal/
// Submission 2213106152 — Accepted, Rust

// My thinking: postorder is left, right, then root.
// I do a root-right-left walk with a stack (the
// mirror image of preorder) and reverse the result
// at the end — that gives me left-right-root.
// Definition for a binary tree node.
// #[derive(Debug, PartialEq, Eq)]
// pub struct TreeNode {
//   pub val: i32,
//   pub left: Option<Rc<RefCell<TreeNode>>>,
//   pub right: Option<Rc<RefCell<TreeNode>>>,
// }
//
// impl TreeNode {
//   #[inline]
//   pub fn new(val: i32) -> Self {
//     TreeNode {
//       val,
//       left: None,
//       right: None
//     }
//   }
// }
use std::rc::Rc;
use std::cell::RefCell;
impl Solution {
    pub fn postorder_traversal(root: Option<Rc<RefCell<TreeNode>>>) -> Vec<i32> {
        let mut result = Vec::new();
        let mut stack = Vec::new();
        if let Some(r) = root {
            stack.push(r);
        }
        while let Some(node) = stack.pop() {
            let node = node.borrow();
            result.push(node.val);
            if let Some(left) = node.left.clone() {
                stack.push(left);
            }
            if let Some(right) = node.right.clone() {
                stack.push(right);
            }
        }
        result.reverse();
        result
    }
}
