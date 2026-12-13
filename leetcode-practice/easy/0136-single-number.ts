// LeetCode 136. Single Number — Easy
// https://leetcode.com/problems/single-number/
// Submission 2213301152 — Accepted, TypeScript

// My thinking: XOR cancels every number that appears twice, leaving only
// the one that appears once.
function singleNumber(nums: number[]): number {
    let result = 0;
    for (const num of nums) {
        result ^= num;
    }
    return result;
}
