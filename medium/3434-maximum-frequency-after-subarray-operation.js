// LeetCode 3434. Maximum Frequency After Subarray Operation — Medium
// https://leetcode.com/problems/maximum-frequency-after-subarray-operation/
// Submission 2207364148 — Accepted, JavaScript

// My thinking: same idea as the Python version — adding to one subarray
// can only turn one other value into k, so I try every value v that
// could be converted. For a fixed v, a subarray gains one k for every v
// inside it and loses one k for every k inside it, so scoring +1 for v,
// -1 for k and 0 for anything else turns it into a maximum-subarray
// problem, solved in one pass with Kadane's algorithm. The answer is
// the k's already present plus the best gain over all v.

/**
 * @param {number[]} nums
 * @param {number} k
 * @return {number}
 */
var maxFrequency = function(nums, k) {
    const base = nums.filter(x => x === k).length;
    let best = base;
    for (let v = 1; v <= 50; v++) {
        if (v === k) continue;
        let cur = 0, gain = 0;
        for (const x of nums) {
            if (x === v) cur += 1;
            else if (x === k) cur -= 1;
            if (cur < 0) cur = 0;
            gain = Math.max(gain, cur);
        }
        best = Math.max(best, base + gain);
    }
    return best;
};
