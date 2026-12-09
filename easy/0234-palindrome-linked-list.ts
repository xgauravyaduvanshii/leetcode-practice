// LeetCode 234. Palindrome Linked List — Easy
// https://leetcode.com/problems/palindrome-linked-list/
// Submission 2213347302 — Accepted, TypeScript

// My thinking: Copy the node values into an array and compare it with
// itself from both ends, which avoids mutating the list.
function isPalindrome(head: ListNode | null): boolean {
    const values: number[] = [];
    let current = head;
    while (current !== null) {
        values.push(current.val);
        current = current.next;
    }
    let left = 0;
    let right = values.length - 1;
    while (left < right) {
        if (values[left] !== values[right]) {
            return false;
        }
        left++;
        right--;
    }
    return true;
}
