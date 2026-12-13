// LeetCode 2929. Distribute Candies Among Children II — Medium
// https://leetcode.com/problems/distribute-candies-among-children-ii/
// Submission 2206030843 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — stars and bars
// for three children, then inclusion-exclusion over the children
// who exceed the limit.
/**
 * @param {number} n
 * @param {number} limit
 * @return {number}
 */
var distributeCandies = function(n, limit) {
    const c2 = (m) => m >= 2 ? m * (m - 1) / 2 : 0;
    return c2(n + 2) - 3 * c2(n - limit + 1) + 3 * c2(n - 2 * limit) - c2(n - 3 * limit - 1);
};
