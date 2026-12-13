// LeetCode 4011. Count Subarrays With Even Odd Ratio I — Medium
// https://leetcode.com/problems/count-subarrays-with-even-odd-ratio-i/
// Submission 2209251165 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — for a subarray,
// let x be the count of even numbers and y the count of odd
// numbers. It is valid when y > 0 and x / y <= a / b, which
// cross-multiplied (all counts non-negative) is b*x <= a*y. Prefix
// counts of evens and odds give x and y for any subarray in O(1),
// so I simply check every pair of endpoints — n is at most 1000,
// so the O(n^2) scan is fast enough.

/**
 * @param {number[]} nums
 * @param {number} a
 * @param {number} b
 * @return {number}
 */
var countRatioSubarrays = function(nums, a, b) {
    const n = nums.length;
    const evenPrefix = new Array(n + 1).fill(0);
    const oddPrefix = new Array(n + 1).fill(0);
    for (let i = 0; i < n; i++) {
        evenPrefix[i + 1] = evenPrefix[i] + (nums[i] % 2 === 0 ? 1 : 0);
        oddPrefix[i + 1] = oddPrefix[i] + (nums[i] % 2 === 1 ? 1 : 0);
    }
    let ans = 0;
    for (let r = 1; r <= n; r++) {
        for (let l = 0; l < r; l++) {
            const x = evenPrefix[r] - evenPrefix[l];
            const y = oddPrefix[r] - oddPrefix[l];
            if (y > 0 && b * x <= a * y) {
                ans++;
            }
        }
    }
    return ans;
};
