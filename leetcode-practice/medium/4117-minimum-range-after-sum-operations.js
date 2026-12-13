// LeetCode 4117. Minimum Range After Sum Operations — Medium
// https://leetcode.com/problems/minimum-range-after-sum-operations/
// Submission 2209511562 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — sort the three
// numbers as x <= y <= z. Doing nothing leaves range z - x. The only
// useful operation is replacing the largest, z, by x + y, which gives
// {x, y, x + y} with range y; every other replacement only grows the
// range, and further operations cannot improve on y. So the answer is
// min(z - x, y).
/**
 * @param {number} a
 * @param {number} b
 * @param {number} c
 * @return {number}
 */
var minRange = function(a, b, c) {
    const v = [a, b, c].sort((x, y) => x - y);
    return Math.min(v[2] - v[0], v[1]);
};
