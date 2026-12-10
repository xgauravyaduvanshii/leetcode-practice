// LeetCode 521. Longest Uncommon Subsequence I — Easy
// https://leetcode.com/problems/longest-uncommon-subsequence-i/
// Submission 2213553311 — Accepted, TypeScript

// My thinking: If the two strings are the same, there is no uncommon
// subsequence at all. Otherwise the longer string itself is a
// subsequence that the other one does not have — so its length is the
// answer.
function findLUSlength(a: string, b: string): number {
    if (a === b) {
        return -1;
    }
    return Math.max(a.length, b.length);
}
