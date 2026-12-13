// LeetCode 169. Majority Element — Easy
// https://leetcode.com/problems/majority-element/
// Submission 2213312345 — Accepted, TypeScript

// My thinking: Boyer-Moore voting — keep a candidate and a count; the
// majority element survives because it outnumbers everything else.
function majorityElement(nums: number[]): number {
    let candidate = nums[0];
    let count = 0;
    for (const num of nums) {
        if (count === 0) {
            candidate = num;
        }
        count += num === candidate ? 1 : -1;
    }
    return candidate;
}
