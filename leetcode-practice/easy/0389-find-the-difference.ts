// LeetCode 389. Find the Difference — Easy
// https://leetcode.com/problems/find-the-difference/
// Submission 2213396941 — Accepted, TypeScript

// My thinking: XOR all characters of both strings together; the paired
// characters cancel out and the one left over is the extra character in t.
function findTheDifference(s: string, t: string): string {
    let x = 0;
    for (const ch of s) {
        x ^= ch.charCodeAt(0);
    }
    for (const ch of t) {
        x ^= ch.charCodeAt(0);
    }
    return String.fromCharCode(x);
}
