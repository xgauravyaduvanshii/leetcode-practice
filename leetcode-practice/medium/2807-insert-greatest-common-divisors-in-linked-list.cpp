// LeetCode 2807. Insert Greatest Common Divisors in Linked List — Medium
// https://leetcode.com/problems/insert-greatest-common-divisors-in-linked-list/
// Submission 2205302403 — Accepted, C++
//
// My thinking: same idea as the Python version — walk the
// list once, splicing a gcd node between each adjacent pair
// and continuing from the second node of the pair.
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    ListNode* insertGreatestCommonDivisors(ListNode* head) {
        ListNode* cur = head;
        while (cur && cur->next) {
            ListNode* nxt = cur->next;
            cur->next = new ListNode(std::gcd(cur->val, nxt->val), nxt);
            cur = nxt;
        }
        return head;
    }
};
