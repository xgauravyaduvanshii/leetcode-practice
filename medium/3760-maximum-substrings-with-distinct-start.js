// LeetCode 3760. Maximum Substrings With Distinct Start — Medium
// https://leetcode.com/problems/maximum-substrings-with-distinct-start/
// Submission 2208417965 — Accepted, JavaScript (1163/1163)
//
// My thinking: any split's first characters are just the distinct
// letters that appear in the string, and every distinct letter can
// start its own piece — cut right before each new letter's first
// occurrence. So the most pieces we can get is exactly the number
// of distinct letters in the string.
/**
 * @param {string} s
 * @return {number}
 */
var maxDistinct = function(s) {
    return new Set(s).size;
};
