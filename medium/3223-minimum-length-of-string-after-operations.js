// LeetCode 3223. Minimum Length of String After Operations — Medium
// https://leetcode.com/problems/minimum-length-of-string-after-operations/
// Submission 2206819814 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — a letter with
// count c shrinks by 2 per operation while c >= 3, so odd counts
// end at 1, even counts at 2, and counts of 1 or 2 stay put.
// Sum the final counts over all letters present.

/**
 * @param {string} s
 * @return {number}
 */
var minimumLength = function(s) {
    const freq = {};
    for (const ch of s) freq[ch] = (freq[ch] || 0) + 1;
    let ans = 0;
    for (const c of Object.values(freq)) {
        if (c < 3) ans += c;
        else if (c % 2 === 1) ans += 1;
        else ans += 2;
    }
    return ans;
};
