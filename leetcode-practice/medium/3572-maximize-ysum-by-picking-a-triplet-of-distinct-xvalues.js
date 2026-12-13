// LeetCode 3572. Maximize Y-Sum by Picking a Triplet of Distinct X-Values — Medium
// https://leetcode.com/problems/maximize-ysum-by-picking-a-triplet-of-distinct-xvalues/
// Submission 2207826303 — Accepted, JavaScript (729/729)
//
// My thinking: same idea as the Python version — only one index per
// x-value can appear in the triplet, and for a fixed x-value the
// best choice is always its largest y, so I keep just the largest y
// for each distinct x and sum the three largest of those. Fewer
// than three distinct x-values means no triplet exists, so I
// return -1.
/**
 * @param {number[]} x
 * @param {number[]} y
 * @return {number}
 */
var maxSumDistinctTriplet = function(x, y) {
    const best = new Map();
    for (let i = 0; i < x.length; i++) {
        if (!best.has(x[i]) || y[i] > best.get(x[i])) {
            best.set(x[i], y[i]);
        }
    }
    if (best.size < 3) return -1;
    const top = [...best.values()].sort((a, b) => b - a);
    return top[0] + top[1] + top[2];
};
