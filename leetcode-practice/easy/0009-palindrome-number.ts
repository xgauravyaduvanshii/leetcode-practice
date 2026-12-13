// LeetCode 9. Palindrome Number — Easy
// https://leetcode.com/problems/palindrome-number/
// Submission 2213243687 — Accepted, TypeScript

// My thinking: a negative number can never read the same backwards, and
// for the rest I reverse the digits the same way as in Reverse Integer
// and check whether the reversed value equals the original.
function isPalindrome(x: number): boolean {
    if (x < 0) return false;
    let rev = 0;
    let n = x;
    while (n > 0) {
        rev = rev * 10 + (n % 10);
        n = Math.trunc(n / 10);
    }
    return rev === x;
}
