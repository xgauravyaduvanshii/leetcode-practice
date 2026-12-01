// LeetCode 3301. Maximize the Total Height of Unique Towers — Medium
// https://leetcode.com/problems/maximize-the-total-height-of-unique-towers/
// Submission 2207087881 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — to maximise the total
// with all distinct heights, sort the caps from largest to smallest and
// give each tower the biggest height still free: its own cap, or one less
// than the previous tower's height, whichever is smaller. If that ever
// drops to zero or below, no assignment works and the answer is -1.

/**
 * @param {number[]} maximumHeight
 * @return {number}
 */
var maximumTotalSum = function(maximumHeight) {
    maximumHeight.sort((a, b) => b - a);
    let total = 0;
    let prev = Infinity;
    for (const cap of maximumHeight) {
        const cur = Math.min(cap, prev - 1);
        if (cur <= 0) return -1;
        total += cur;
        prev = cur;
    }
    return total;
};
