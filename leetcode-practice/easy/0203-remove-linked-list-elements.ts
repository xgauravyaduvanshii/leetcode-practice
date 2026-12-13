// LeetCode 203. Remove Linked List Elements — Easy
// https://leetcode.com/problems/remove-linked-list-elements/
// Submission 2213323871 — Accepted, TypeScript

// My thinking: Walk the list with a dummy head in front so removing the
// first node is the same as removing any other, skipping every node whose
// value matches.
function removeElements(head: ListNode | null, val: number): ListNode | null {
    const dummy = new ListNode(0, head);
    let current = dummy;
    while (current.next !== null) {
        if (current.next.val === val) {
            current.next = current.next.next;
        } else {
            current = current.next;
        }
    }
    return dummy.next;
}
