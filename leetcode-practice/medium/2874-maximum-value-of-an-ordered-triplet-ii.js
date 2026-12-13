// LeetCode 2874. Maximum Value of an Ordered Triplet II — Medium
// https://leetcode.com/problems/maximum-value-of-an-ordered-triplet-ii/
// Submission 2205962758 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — precompute the
// largest value before each position and the largest after it,
// then for every middle index j take
// (prefix_max[j-1] - nums[j]) * suffix_max[j+1] and keep the best,
// never below 0.
/**
 * @param {number[]} nums
 * @return {number}
 */
var maximumTripletValue = function(nums) {
    const n = nums.length;
    const prefixMax = new Array(n);
    prefixMax[0] = nums[0];
    for (let i = 1; i < n; i++) {
        prefixMax[i] = Math.max(prefixMax[i - 1], nums[i]);
    }
    const suffixMax = new Array(n);
    suffixMax[n - 1] = nums[n - 1];
    for (let i = n - 2; i >= 0; i--) {
        suffixMax[i] = Math.max(suffixMax[i + 1], nums[i]);
    }
    let ans = 0;
    for (let j = 1; j < n - 1; j++) {
        ans = Math.max(ans, (prefixMax[j - 1] - nums[j]) * suffixMax[j + 1]);
    }
    return ans;
};
