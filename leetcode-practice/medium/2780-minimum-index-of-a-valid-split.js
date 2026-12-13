// LeetCode 2780. Minimum Index of a Valid Split — Medium
// https://leetcode.com/problems/minimum-index-of-a-valid-split/
// Submission 2205276242 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — Boyer-Moore
// finds the dominant element, then the first split where it
// stays dominant on both sides is the answer.
/**
 * @param {number[]} nums
 * @return {number}
 */
var minimumIndex = function(nums) {
    let cand = 0, count = 0;
    for (const v of nums) {
        if (count === 0) { cand = v; count = 1; }
        else if (v === cand) count++;
        else count--;
    }
    const total = nums.filter(v => v === cand).length;
    const n = nums.length;
    let left = 0;
    for (let i = 0; i < n; i++) {
        if (nums[i] === cand) left++;
        if (i < n - 1 && left * 2 > i + 1 && (total - left) * 2 > n - i - 1) return i;
    }
    return -1;
};
