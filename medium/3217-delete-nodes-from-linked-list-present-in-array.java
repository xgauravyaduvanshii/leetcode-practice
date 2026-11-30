// LeetCode 3217. Delete Nodes From Linked List Present in Array — Medium
// https://leetcode.com/problems/delete-nodes-from-linked-list-present-in-array/
// Submission 2206771647 — Accepted, Java
//
// My thinking: same idea as the Python version — a HashSet of
// values to delete, one pass with a dummy head unlinking
// matching nodes.

class Solution {
    public ListNode modifiedList(int[] nums, ListNode head) {
        java.util.Set<Integer> remove = new java.util.HashSet<>();
        for (int x : nums) remove.add(x);
        ListNode dummy = new ListNode(0, head);
        ListNode cur = dummy;
        while (cur.next != null) {
            if (remove.contains(cur.next.val)) {
                cur.next = cur.next.next;
            } else {
                cur = cur.next;
            }
        }
        return dummy.next;
    }
}
