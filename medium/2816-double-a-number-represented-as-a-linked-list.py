# LeetCode 2816. Double a Number Represented as a Linked List — Medium
# https://leetcode.com/problems/double-a-number-represented-as-a-linked-list/
# Submission 2205317052 — Accepted, Python3
#
# My thinking: reverse the list so the least significant
# digit comes first, double each digit carrying the tens
# over, then reverse back. A leftover carry becomes a new
# leading node (e.g. 999 -> 1998).
class Solution:
    def doubleIt(self, head):
        def reverse(node):
            prev = None
            while node:
                node.next, prev, node = prev, node, node.next
            return prev

        head = reverse(head)
        cur, carry = head, 0
        while cur:
            total = cur.val * 2 + carry
            cur.val, carry = total % 10, total // 10
            cur = cur.next
        head = reverse(head)
        if carry:
            head = ListNode(carry, head)
        return head
