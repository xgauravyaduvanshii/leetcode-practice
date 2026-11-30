// LeetCode 3039. Apply Operations to Make String Empty — Medium
// https://leetcode.com/problems/apply-operations-to-make-string-empty/
// Submission 2206390723 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — round r removes the
// r-th occurrence of every letter, so the string before the last
// round is the max-frequency-th occurrence of each letter that
// appears that often, in original order.
var lastNonEmptyString = function(s) {
    const freq = new Array(26).fill(0);
    for (const ch of s) freq[ch.charCodeAt(0) - 97]++;
    const mx = Math.max(...freq);
    const seen = new Array(26).fill(0);
    let ans = '';
    for (const ch of s) {
        const i = ch.charCodeAt(0) - 97;
        seen[i]++;
        if (seen[i] === mx) ans += ch;
    }
    return ans;
};
