// LeetCode 110. Balanced Binary Tree — Easy
// https://leetcode.com/problems/balanced-binary-tree/
// Submission 2213086318 — Accepted, Rust

// My thinking: a tree is balanced when both children are
// balanced and their heights differ by at most one. I let
// the height function return -1 as a signal that a subtree
// is already unbalanced, so the bad news travels straight up.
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
    pub fn is_balanced(root: Option<Rc<RefCell<TreeNode>>>) -> bool {
        fn height(node: &Option<Rc<RefCell<TreeNode>>>) -> i32 {
            match node {
                None => 0,
                Some(n) => {
                    let n = n.borrow();
                    let left = height(&n.left);
                    if left == -1 {
                        return -1;
                    }
                    let right = height(&n.right);
                    if right == -1 {
                        return -1;
                    }
                    if (left - right).abs() > 1 {
                        return -1;
                    }
                    1 + left.max(right)
                }
            }
        }
        height(&root) != -1
    }
}
