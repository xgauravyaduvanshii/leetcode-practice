// LeetCode 83. Remove Duplicates from Sorted List — Easy
// https://leetcode.com/problems/remove-duplicates-from-sorted-list/
// Submission 2213272399 — Accepted, TypeScript

// My thinking: Walk the list once; whenever the next node has the same
// value, skip it by rewiring the pointer.
function deleteDuplicates(head: ListNode | null): ListNode | null {
    let current = head;
    while (current !== null && current.next !== null) {
        if (current.val === current.next.val) {
            current.next = current.next.next;
        } else {
            current = current.next;
        }
    }
    return head;
}
