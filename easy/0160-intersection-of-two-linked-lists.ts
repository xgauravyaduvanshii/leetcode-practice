// LeetCode 160. Intersection of Two Linked Lists — Easy
// https://leetcode.com/problems/intersection-of-two-linked-lists/
// Submission 2213309083 — Accepted, TypeScript

// My thinking: Two pointers each switch to the other list's head at the
// end; they travel the same total distance and meet at the intersection,
// or both hit null. (TypeScript IS offered here, unlike Rust.)
function getIntersectionNode(headA: ListNode | null, headB: ListNode | null): ListNode | null {
    let a = headA;
    let b = headB;
    while (a !== b) {
        a = a === null ? headB : a.next;
        b = b === null ? headA : b.next;
    }
    return a;
}
