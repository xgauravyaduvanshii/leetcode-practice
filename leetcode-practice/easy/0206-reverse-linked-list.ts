// LeetCode 206. Reverse Linked List — Easy
// https://leetcode.com/problems/reverse-linked-list/
// Submission 2213328555 — Accepted, TypeScript

// My thinking: Walk the list once, flipping each node's next pointer to
// point at the node before it and carrying the new head along.
function reverseList(head: ListNode | null): ListNode | null {
    let prev: ListNode | null = null;
    let current = head;
    while (current !== null) {
        const next = current.next;
        current.next = prev;
        prev = current;
        current = next;
    }
    return prev;
}
