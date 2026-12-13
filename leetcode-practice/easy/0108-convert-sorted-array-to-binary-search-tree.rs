// LeetCode 108. Convert Sorted Array to Binary Search Tree — Easy
// https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/
// Submission 2213084236 — Accepted, Rust

// My thinking: the middle element makes the perfect root —
// everything smaller goes left, everything bigger goes
// right, and both sides stay balanced. I repeat the same
// step on each half until nothing is left.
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
    pub fn sorted_array_to_bst(nums: Vec<i32>) -> Option<Rc<RefCell<TreeNode>>> {
        fn build(nums: &[i32], lo: i32, hi: i32) -> Option<Rc<RefCell<TreeNode>>> {
            if lo > hi {
                return None;
            }
            let mid = (lo + hi) / 2;
            let mut node = TreeNode::new(nums[mid as usize]);
            node.left = build(nums, lo, mid - 1);
            node.right = build(nums, mid + 1, hi);
            Some(Rc::new(RefCell::new(node)))
        }
        build(&nums, 0, nums.len() as i32 - 1)
    }
}
