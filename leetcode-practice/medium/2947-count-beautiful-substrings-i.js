// LeetCode 2947. Count Beautiful Substrings I — Medium
// https://leetcode.com/problems/count-beautiful-substrings-i/
// Submission 2206052006 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — enumerate every
// substring, count vowels and consonants as the right end extends,
// and add one when the counts are equal and their product is
// divisible by k.
/**
 * @param {string} s
 * @param {number} k
 * @return {number}
 */
var beautifulSubstrings = function(s, k) {
    const vowels = new Set(['a', 'e', 'i', 'o', 'u']);
    const n = s.length;
    let ans = 0;
    for (let i = 0; i < n; i++) {
        let v = 0, c = 0;
        for (let j = i; j < n; j++) {
            if (vowels.has(s[j])) v++;
            else c++;
            if (v === c && (v * c) % k === 0) ans++;
        }
    }
    return ans;
};
