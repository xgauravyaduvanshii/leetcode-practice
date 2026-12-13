// LeetCode 4134. K-Step Array Simulation — Easy
// https://leetcode.com/problems/k-step-array-simulation/
// Submission 2210567574 — Accepted, JavaScript (1000/1000 testcases)
//
// My thinking: one step updates every element at the same time, using the
// values from before the step. An element grows by 1 when it is bigger
// than its left neighbour, and shrinks by 1 when it is less than or equal
// to its right neighbour; an element with no neighbour on a side simply
// skips that side's rule. I write each step into a fresh copy of the
// array so no update leaks into the same step, and repeat that k times.
var simulateArray = function(nums, k) { const n = nums.length; for (let step = 0; step < k; step++) { const updated = nums.slice(); for (let i = 0; i < n; i++) { if (i > 0 && nums[i] > nums[i - 1]) updated[i]++; if (i < n - 1 && nums[i] <= nums[i + 1]) updated[i]--; } nums = updated; } return nums; };
