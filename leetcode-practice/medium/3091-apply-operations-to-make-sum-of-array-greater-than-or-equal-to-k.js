// LeetCode 3091. Apply Operations to Make Sum of Array Greater Than or Equal to K — Medium
// https://leetcode.com/problems/apply-operations-to-make-sum-of-array-greater-than-or-equal-to-k/
// Submission 2206565535 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — grow one element
// to some value x (x - 1 increments), then duplicate it until the
// sum reaches k, which takes ceil(k / x) - 1 extra copies. Try
// every x from 1 to k and keep the smallest total.

var minOperations = function(k) {
    let ans = Infinity;
    for (let x = 1; x <= k; x++) ans = Math.min(ans, x - 1 + Math.max(0, Math.ceil(k / x) - 1));
    return ans;
};
