// LeetCode 3355. Zero Array Transformation I — Medium
// https://leetcode.com/problems/zero-array-transformation-i/
// Submission 2207134456 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — each query lets me
// decrement any subset of its range by 1, so over all queries an index
// can be decremented at most once per query covering it. The array can
// become all zeros exactly when every index is covered at least nums[i]
// times. I count the coverage with a difference array (+1 at each
// query's start, -1 just past its end), then one prefix-sum sweep
// checks every index.

function isZeroArray(nums: number[], queries: number[][]): boolean {
    const n = nums.length;
    const diff = new Array<number>(n + 1).fill(0);
    for (const [l, r] of queries) {
        diff[l] += 1;
        if (r + 1 < n) diff[r + 1] -= 1;
    }
    let cur = 0;
    for (let i = 0; i < n; i++) {
        cur += diff[i];
        if (cur < nums[i]) return false;
    }
    return true;
};
