// LeetCode 101. Symmetric Tree — Easy
// https://leetcode.com/problems/symmetric-tree/
// Submission 2213081778 — Accepted, Rust

// My thinking: the tree is symmetric if its left half
// mirrors its right half. I compare the two sides
// pairwise — outer with outer, inner with inner.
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
    pub fn is_symmetric(root: Option<Rc<RefCell<TreeNode>>>) -> bool {
        fn mirror(
            left: &Option<Rc<RefCell<TreeNode>>>,
            right: &Option<Rc<RefCell<TreeNode>>>,
        ) -> bool {
            match (left, right) {
                (None, None) => true,
                (Some(a), Some(b)) => {
                    let a = a.borrow();
                    let b = b.borrow();
                    a.val == b.val
                        && mirror(&a.left, &b.right)
                        && mirror(&a.right, &b.left)
                }
                _ => false,
            }
        }
        match &root {
            None => true,
            Some(r) => {
                let r = r.borrow();
                mirror(&r.left, &r.right)
            }
        }
    }
}
