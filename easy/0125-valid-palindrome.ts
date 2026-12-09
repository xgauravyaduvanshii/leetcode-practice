// LeetCode 125. Valid Palindrome — Easy
// https://leetcode.com/problems/valid-palindrome/
// Submission 2213299073 — Accepted, TypeScript

// My thinking: Strip everything that is not a letter or digit, lowercase
// it, and compare the string with its reverse.
function isPalindrome(s: string): boolean {
    const cleaned = s.toLowerCase().replace(/[^a-z0-9]/g, "");
    let left = 0;
    let right = cleaned.length - 1;
    while (left < right) {
        if (cleaned[left] !== cleaned[right]) {
            return false;
        }
        left++;
        right--;
    }
    return true;
}
