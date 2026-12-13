// LeetCode 268. Missing Number — Easy
// https://leetcode.com/problems/missing-number/
// Submission 2213361838 — Accepted, TypeScript

// My thinking: The numbers 0 through n should sum to n times n plus 1
// over 2, so the missing one is that total minus the sum of the array.
function missingNumber(nums: number[]): number {
    const n = nums.length;
    const expected = (n * (n + 1)) / 2;
    let actual = 0;
    for (const num of nums) {
        actual += num;
    }
    return expected - actual;
}
