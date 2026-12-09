// LeetCode 94. Binary Tree Inorder Traversal — Easy
// https://leetcode.com/problems/binary-tree-inorder-traversal/
// Submission 2213078324 — Accepted, Rust

// My thinking: inorder means left, then the node itself,
// then right. I do it with a stack instead of recursion:
// push left children until there are none, then visit the
// top of the stack and move to its right child.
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
    pub fn inorder_traversal(root: Option<Rc<RefCell<TreeNode>>>) -> Vec<i32> {
        let mut result = Vec::new();
        let mut stack: Vec<Rc<RefCell<TreeNode>>> = Vec::new();
        let mut node = root;
        while node.is_some() || !stack.is_empty() {
            while let Some(n) = node {
                stack.push(n.clone());
                node = n.borrow().left.clone();
            }
            let n = stack.pop().unwrap();
            result.push(n.borrow().val);
            node = n.borrow().right.clone();
        }
        result
    }
}
