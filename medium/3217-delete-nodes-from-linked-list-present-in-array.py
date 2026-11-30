# LeetCode 3217. Delete Nodes From Linked List Present in Array — Medium
# https://leetcode.com/problems/delete-nodes-from-linked-list-present-in-array/
# Submission 2206771252 — Accepted, Python3
#
# My thinking: put the values to delete in a set, then walk
# the list once with a dummy head, unlinking any node whose
# value is in the set and keeping the rest. One pass, and the
# dummy handles deletions at the head.

from typing import List, Optional


class Solution:
    def modifiedList(self, nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:
        remove = set(nums)
        dummy = ListNode(0, head)
        cur = dummy
        while cur.next:
            if cur.next.val in remove:
                cur.next = cur.next.next
            else:
                cur = cur.next
        return dummy.next
