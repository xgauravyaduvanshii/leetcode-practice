// LeetCode 2909. Minimum Sum of Mountain Triplets II — Medium
// https://leetcode.com/problems/minimum-sum-of-mountain-triplets-ii/
// Submission 2206004776 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — for each peak j
// the cheapest feet are the smallest values before and after it,
// so prefix and suffix minimums give the best sum per peak, and
// no valid peak means -1.
/**
 * @param {number[]} nums
 * @return {number}
 */
var minimumSum = function(nums) {
    const n = nums.length;
    const prefixMin = new Array(n);
    prefixMin[0] = nums[0];
    for (let i = 1; i < n; i++) {
        prefixMin[i] = Math.min(prefixMin[i - 1], nums[i]);
    }
    const suffixMin = new Array(n);
    suffixMin[n - 1] = nums[n - 1];
    for (let i = n - 2; i >= 0; i--) {
        suffixMin[i] = Math.min(suffixMin[i + 1], nums[i]);
    }
    let ans = Infinity;
    for (let j = 1; j < n - 1; j++) {
        if (prefixMin[j - 1] < nums[j] && suffixMin[j + 1] < nums[j]) {
            ans = Math.min(ans, prefixMin[j - 1] + nums[j] + suffixMin[j + 1]);
        }
    }
    return ans === Infinity ? -1 : ans;
};
