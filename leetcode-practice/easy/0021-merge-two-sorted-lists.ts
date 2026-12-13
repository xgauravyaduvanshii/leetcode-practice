// LeetCode 21. Merge Two Sorted Lists — Easy
// https://leetcode.com/problems/merge-two-sorted-lists/
// Submission 2213249512 — Accepted, TypeScript

// My thinking: I walk both lists together with a dummy head, always
// attaching the smaller current node, then attach whichever list still
// has nodes left, since both lists are already sorted.
function mergeTwoLists(list1: ListNode | null, list2: ListNode | null): ListNode | null {
    const dummy = new ListNode(0);
    let tail = dummy;
    let a = list1, b = list2;
    while (a !== null && b !== null) {
        if (a.val <= b.val) { tail.next = a; a = a.next; }
        else { tail.next = b; b = b.next; }
        tail = tail.next;
    }
    tail.next = a !== null ? a : b;
    return dummy.next;
}
