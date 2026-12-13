// LeetCode 409. Longest Palindrome — Easy
// https://leetcode.com/problems/longest-palindrome/
// Submission 2213409552 — Accepted, TypeScript

// My thinking: Count each letter, use all even counts fully, and add one
// extra character in the centre if any letter has an odd count.
function longestPalindrome(s: string): number {
    const counts = new Map<string, number>();
    for (const ch of s) {
        counts.set(ch, (counts.get(ch) ?? 0) + 1);
    }
    let length = 0;
    let hasOdd = false;
    for (const c of counts.values()) {
        if (c % 2 === 0) {
            length += c;
        } else {
            length += c - 1;
            hasOdd = true;
        }
    }
    return hasOdd ? length + 1 : length;
}
