// LeetCode 303. Range Sum Query - Immutable — Easy
// https://leetcode.com/problems/range-sum-query-immutable/
// Submission 2213372117 — Accepted, TypeScript

// My thinking: Precompute prefix sums once in the constructor so each
// range sum is a single subtraction of two prefix values.
class NumArray {
    private prefix: number[];

    constructor(nums: number[]) {
        this.prefix = new Array(nums.length + 1).fill(0);
        for (let i = 0; i < nums.length; i++) {
            this.prefix[i + 1] = this.prefix[i] + nums[i];
        }
    }

    sumRange(left: number, right: number): number {
        return this.prefix[right + 1] - this.prefix[left];
    }
}
