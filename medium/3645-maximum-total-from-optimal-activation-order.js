// LeetCode 3645. Maximum Total from Optimal Activation Order — Medium
// https://leetcode.com/problems/maximum-total-from-optimal-activation-order/
// Submission 2208017146 — Accepted, JavaScript (964/964)
//
// My thinking: same idea as the Python version — an element
// with limit j can only be activated while fewer than j
// elements are active, and once x elements are active every
// element with limit at most x is dead for good. So from a
// group of m elements sharing limit j, at most min(j, m) can
// ever be taken, and taking the largest ones is best. I group
// the values by limit, sort each group descending, and sum its
// top min(j, m) values. O(n log n) time, O(n) extra space.
var maxTotal = function(value, limit) {
    const groups = new Map();
    for (let i = 0; i < value.length; i++) {
        if (!groups.has(limit[i])) groups.set(limit[i], []);
        groups.get(limit[i]).push(value[i]);
    }
    let total = 0;
    for (const [lim, vals] of groups) {
        vals.sort((a, b) => b - a);
        const take = Math.min(lim, vals.length);
        for (let i = 0; i < take; i++) total += vals[i];
    }
    return total;
};
