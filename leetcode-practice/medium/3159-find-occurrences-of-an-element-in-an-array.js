// LeetCode 3159. Find Occurrences of an Element in an Array — Medium
// https://leetcode.com/problems/find-occurrences-of-an-element-in-an-array/
// Submission 2206742730 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — collect the
// indices where x occurs once, in order; the q-th occurrence is
// pos[q - 1], or -1 when there are fewer than q.

var occurrencesOfElement = function(nums, queries, x) {
    const pos = [];
    for (let i = 0; i < nums.length; i++) {
        if (nums[i] === x) pos.push(i);
    }
    return queries.map(q => q <= pos.length ? pos[q - 1] : -1);
};
