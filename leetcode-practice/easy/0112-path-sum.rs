// LeetCode 112. Path Sum — Easy
// https://leetcode.com/problems/path-sum/
// Submission 2213088657 — Accepted, Rust

// My thinking: I walk down from the root, subtracting
// each node's value from the target as I go. When I
// reach a leaf, the remaining target has to be exactly
// that leaf's value. If either side works, the answer
// is yes.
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
    pub fn has_path_sum(root: Option<Rc<RefCell<TreeNode>>>, target_sum: i32) -> bool {
        fn has(node: &Option<Rc<RefCell<TreeNode>>>, target: i32) -> bool {
            match node {
                None => false,
                Some(n) => {
                    let n = n.borrow();
                    if n.left.is_none() && n.right.is_none() {
                        return n.val == target;
                    }
                    let remaining = target - n.val;
                    has(&n.left, remaining) || has(&n.right, remaining)
                }
            }
        }
        has(&root, target_sum)
    }
}
