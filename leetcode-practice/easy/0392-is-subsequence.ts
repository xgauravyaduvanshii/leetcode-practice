// LeetCode 392. Is Subsequence — Easy
// https://leetcode.com/problems/is-subsequence/
// Submission 2213398901 — Accepted, TypeScript

// My thinking: Walk through t with a pointer for s, advancing the s
// pointer whenever the characters match, and succeed if the whole of s is
// consumed.
function isSubsequence(s: string, t: string): boolean {
    let i = 0;
    for (let j = 0; j < t.length && i < s.length; j++) {
        if (t[j] === s[i]) {
            i++;
        }
    }
    return i === s.length;
}
