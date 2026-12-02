// LeetCode 3724. Minimum Operations to Transform Array — Medium
// https://leetcode.com/problems/minimum-operations-to-transform-array/
// Submission 2208201605 — Accepted, JavaScript (1011/1011)
//
// My thinking: same idea as the Python version — every
// position i except the appended one simply has to change
// from nums1[i] to nums2[i], costing |nums1[i] - nums2[i]|,
// and the append itself costs 1. For the appended index
// j, one value has to serve two targets: I first move
// nums1[j] to some value x (paying |nums1[j] - x|), append
// a copy of it, then move position j from x to nums2[j]
// and move the copy from x to nums2[n]. So the cost tied
// to j is |nums1[j] - x| + |x - nums2[j]| + |x - nums2[n]|,
// which is minimized by taking x as the median of the
// three values — the point that minimizes the sum of
// absolute distances to them. I take the minimum over all
// choices of j, replacing j's plain |nums1[j] - nums2[j]|
// term in the base cost with that median cost, plus the 1
// append operation. O(n) time, O(1) extra space.
/**
 * @param {number[]} nums1
 * @param {number[]} nums2
 * @return {number}
 */
var minOperations = function(nums1, nums2) {
    const n = nums1.length;
    let base = 0;
    for (let i = 0; i < n; i++) {
        base += Math.abs(nums1[i] - nums2[i]);
    }
    let best = Infinity;
    for (let j = 0; j < n; j++) {
        const a = nums1[j], b = nums2[j], c = nums2[n];
        const median = [a, b, c].sort((x, y) => x - y)[1];
        const medianCost = Math.abs(a - median) + Math.abs(b - median) + Math.abs(c - median);
        const total = base - Math.abs(a - b) + medianCost + 1;
        if (total < best) {
            best = total;
        }
    }
    return best;
};
