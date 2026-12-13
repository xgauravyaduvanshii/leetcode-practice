// LeetCode 141. Linked List Cycle — Easy
// https://leetcode.com/problems/linked-list-cycle/
// Submission 2213302667 — Accepted, TypeScript

// My thinking: A slow pointer and a fast pointer; if the fast one ever
// meets the slow one, the list loops, and if it reaches the end, it does
// not. (TypeScript IS offered here, unlike Rust.)
function hasCycle(head: ListNode | null): boolean {
    let slow = head;
    let fast = head;
    while (fast !== null && fast.next !== null) {
        slow = slow!.next;
        fast = fast.next.next;
        if (slow === fast) {
            return true;
        }
    }
    return false;
}
