// LeetCode 206. Reverse Linked List — Easy
// https://leetcode.com/problems/reverse-linked-list/
// Submission 2213116877 — Accepted, Rust

// My thinking: I walk through the list one node at a
// time, and flip each node's arrow to point at the
// node before it instead of the next one. I keep a
// pointer to the previous node so I do not lose it,
// and at the end that previous pointer is the new head.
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
    pub fn reverse_list(head: Option<Box<ListNode>>) -> Option<Box<ListNode>> {
        let mut prev = None;
        let mut cur = head;
        while let Some(mut node) = cur {
            let next = node.next.take();
            node.next = prev;
            prev = Some(node);
            cur = next;
        }
        prev
    }
}
