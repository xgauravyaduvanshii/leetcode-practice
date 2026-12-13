// LeetCode 83. Remove Duplicates from Sorted List — Easy
// https://leetcode.com/problems/remove-duplicates-from-sorted-list/
// Submission 2213075232 — Accepted, Rust

// My thinking: the list is sorted, so any duplicates sit
// right next to each other. I walk along and whenever two
// neighbours match, I skip the second one.
// Definition for singly-linked list.
// #[derive(PartialEq, Eq, Clone, Debug)]
// pub struct ListNode {
//   pub val: i32,
//   pub next: Option<Box<ListNode>>
// }
//
// impl ListNode {
//   #[inline]
//   fn new(val: i32) -> Self {
//     ListNode { next: None, val }
//   }
// }
impl Solution {
    pub fn delete_duplicates(head: Option<Box<ListNode>>) -> Option<Box<ListNode>> {
        let mut head = head;
        let mut cur = head.as_mut();
        while let Some(node) = cur {
            while node.next.is_some() && node.next.as_ref().unwrap().val == node.val {
                node.next = node.next.as_mut().unwrap().next.take();
            }
            cur = node.next.as_mut();
        }
        head
    }
}
