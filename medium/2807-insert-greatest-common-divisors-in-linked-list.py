# LeetCode 2807. Insert Greatest Common Divisors in Linked List — Medium
# https://leetcode.com/problems/insert-greatest-common-divisors-in-linked-list/
# Submission 2205300835 — Accepted, Python3
#
# My thinking: walk the list once; between each pair of
# adjacent nodes, splice in a new node holding the gcd of
# the two values, then continue from the second node of the
# pair. A single node needs no insertion.
import math


class Solution:
    def insertGreatestCommonDivisors(self, head):
        cur = head
        while cur and cur.next:
            nxt = cur.next
            cur.next = ListNode(math.gcd(cur.val, nxt.val), nxt)
            cur = nxt
        return head
