// LeetCode 203. Remove Linked List Elements — Easy
// https://leetcode.com/problems/remove-linked-list-elements/
// Submission 2213114215 — Accepted, Rust

// My thinking: a dummy node in front of the head makes
// this much easier — then even the first node can be
// removed the same way as the rest. I walk along, and
// whenever the next node's value matches, I skip over
// it; otherwise I move forward.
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
    pub fn remove_elements(head: Option<Box<ListNode>>, val: i32) -> Option<Box<ListNode>> {
        let mut dummy = Box::new(ListNode::new(0));
        dummy.next = head;
        let mut cur = &mut dummy;
        while let Some(next) = cur.next.as_mut() {
            if next.val == val {
                cur.next = next.next.take();
            } else {
                cur = cur.next.as_mut().unwrap();
            }
        }
        dummy.next
    }
}
