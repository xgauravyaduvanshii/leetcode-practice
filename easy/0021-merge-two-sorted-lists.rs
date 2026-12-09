// LeetCode 21. Merge Two Sorted Lists — Easy
// https://leetcode.com/problems/merge-two-sorted-lists/
// Submission 2213056650 — Accepted, Rust

// My thinking: both lists are already sorted, so I just
// walk through them together and always pick the smaller
// front node. A dummy node at the start makes the code
// much simpler — I do not have to handle the first node
// as a special case.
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
    pub fn merge_two_lists(
        list1: Option<Box<ListNode>>,
        list2: Option<Box<ListNode>>,
    ) -> Option<Box<ListNode>> {
        let mut dummy = Box::new(ListNode::new(0));
        let mut tail = &mut dummy;
        let mut l1 = list1;
        let mut l2 = list2;
        while l1.is_some() && l2.is_some() {
            if l1.as_ref().unwrap().val <= l2.as_ref().unwrap().val {
                let next = l1.as_mut().unwrap().next.take();
                tail.next = l1;
                l1 = next;
            } else {
                let next = l2.as_mut().unwrap().next.take();
                tail.next = l2;
                l2 = next;
            }
            tail = tail.next.as_mut().unwrap();
        }
        // one list is finished — attach whatever is left
        tail.next = if l1.is_some() { l1 } else { l2 };
        dummy.next
    }
}
