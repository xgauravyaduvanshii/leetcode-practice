// LeetCode 2816. Double a Number Represented as a Linked List — Medium
// https://leetcode.com/problems/double-a-number-represented-as-a-linked-list/
// Submission 2205318091 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — reverse the
// list, double each digit with carry, reverse back, and
// prepend a node when a carry is left over.
/**
 * Definition for singly-linked list.
 * class ListNode {
 *     val: number
 *     next: ListNode | null
 *     constructor(val?: number, next?: ListNode | null) {
 *         this.val = (val===undefined ? 0 : val)
 *         this.next = (next===undefined ? null : next)
 *     }
 * }
 */

function doubleIt(head: ListNode | null): ListNode | null {
    function reverse(node: ListNode | null): ListNode | null {
        let prev: ListNode | null = null;
        while (node) {
            const nxt = node.next;
            node.next = prev;
            prev = node;
            node = nxt;
        }
        return prev;
    }
    head = reverse(head);
    let cur = head;
    let carry = 0;
    while (cur) {
        const total = cur.val * 2 + carry;
        cur.val = total % 10;
        carry = Math.floor(total / 10);
        cur = cur.next;
    }
    head = reverse(head);
    if (carry) head = new ListNode(carry, head);
    return head;
}
