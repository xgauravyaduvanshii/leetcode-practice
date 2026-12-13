// LeetCode 3863. Minimum Operations to Sort a String — Medium
// https://leetcode.com/problems/minimum-operations-to-sort-a-string/
// Submission 2208803157 — Accepted, JavaScript (1291/1291)
//
// My thinking: one operation sorts a proper substring, never the whole
// string. If s is already sorted the answer is 0. With two characters
// an unsorted string can never be fixed, because the only proper
// substrings are single characters — so the answer is -1. Otherwise
// one operation is enough when the first character is already the
// minimum (sort the rest) or the last is already the maximum (sort the
// front). The hard case is when the minimum sits only at the last
// position and the maximum only at the first: every operation leaves
// one of them stranded at an end, so it takes 3. In every other case
// two operations do it — first move the minimum out of the way, then
// sort the rest.

/**
 * @param {string} s
 * @return {number}
 */
var minOperations = function(s) {
    const ordered = s.split("").sort().join("");
    if (s === ordered) {
        return 0;
    }
    if (s[0] === ordered[0] || s[s.length - 1] === ordered[ordered.length - 1]) {
        return 1;
    }
    if (s.length === 2) {
        return -1;
    }
    const smallest = ordered[0];
    const largest = ordered[ordered.length - 1];
    const countOf = (ch) => s.split(ch).length - 1;
    if (
        countOf(smallest) === 1 && s[s.length - 1] === smallest &&
        countOf(largest) === 1 && s[0] === largest
    ) {
        return 3;
    }
    return 2;
};
