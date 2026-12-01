// LeetCode 3228. Maximum Number of Operations to Move Ones to the End — Medium
// https://leetcode.com/problems/maximum-number-of-operations-to-move-ones-to-the-end/
// Submission 2206825920 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — each '1' can
// cross each zero block to its right once, so at the start of
// every zero block (a '0' preceded by a '1') add the number of
// '1's seen so far.

function maxOperations(s: string): number {
    let ans = 0;
    let ones = 0;
    for (let i = 0; i < s.length; i++) {
        if (s[i] === '1') {
            ones++;
        } else if (ones > 0 && (i === 0 || s[i - 1] === '1')) {
            ans += ones;
        }
    }
    return ans;
};
