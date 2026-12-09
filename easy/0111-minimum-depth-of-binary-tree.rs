// LeetCode 111. Minimum Depth of Binary Tree — Easy
// https://leetcode.com/problems/minimum-depth-of-binary-tree/
// Submission 2213087139 — Accepted, Rust

// My thinking: the depth of a leaf is 1. If a node has
// only one child, I have to go down that side — I cannot
// count the missing side as 0. If it has both children,
// I take the smaller of the two depths and add 1.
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
    pub fn min_depth(root: Option<Rc<RefCell<TreeNode>>>) -> i32 {
        fn depth(node: &Option<Rc<RefCell<TreeNode>>>) -> i32 {
            match node {
                None => 0,
                Some(n) => {
                    let n = n.borrow();
                    if n.left.is_none() && n.right.is_none() {
                        return 1;
                    }
                    if n.left.is_none() {
                        return 1 + depth(&n.right);
                    }
                    if n.right.is_none() {
                        return 1 + depth(&n.left);
                    }
                    1 + depth(&n.left).min(depth(&n.right))
                }
            }
        }
        depth(&root)
    }
}
