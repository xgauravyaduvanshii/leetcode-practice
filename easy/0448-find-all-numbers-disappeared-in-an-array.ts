// LeetCode 448. Find All Numbers Disappeared in an Array — Easy
// https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/
// Submission 2213420391 — Accepted, TypeScript

// My thinking: Use each value as an index and mark that position
// negative, then the positions that stay positive are exactly the missing
// numbers.
function findDisappearedNumbers(nums: number[]): number[] {
    for (const n of nums) {
        const idx = Math.abs(n) - 1;
        if (nums[idx] > 0) {
            nums[idx] = -nums[idx];
        }
    }
    const result: number[] = [];
    for (let i = 0; i < nums.length; i++) {
        if (nums[i] > 0) {
            result.push(i + 1);
        }
    }
    return result;
}
