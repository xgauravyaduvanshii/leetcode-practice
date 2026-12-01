// LeetCode 3326. Minimum Division Operations to Make Array Non Decreasing — Medium
// https://leetcode.com/problems/minimum-division-operations-to-make-array-non-decreasing/
// Submission 2207114758 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — dividing by the
// greatest proper divisor leaves the smallest prime factor, and a prime
// cannot be reduced further, so each element changes at most once.
// Scanning from right to left, I only shrink an element when it is
// bigger than its right neighbour, and only to its smallest prime
// factor; if even that is too big, the answer is -1.

function minOperations(nums: number[]): number {
    const limit = Math.max(...nums);
    const spf = new Array<number>(limit + 1);
    for (let i = 0; i <= limit; i++) spf[i] = i;
    for (let i = 2; i * i <= limit; i++) {
        if (spf[i] === i) {
            for (let j = i * i; j <= limit; j += i) {
                if (spf[j] === j) spf[j] = i;
            }
        }
    }
    let ops = 0;
    let next = nums[nums.length - 1];
    for (let i = nums.length - 2; i >= 0; i--) {
        if (nums[i] <= next) {
            next = nums[i];
        } else {
            const p = spf[nums[i]];
            if (p > next) return -1;
            ops++;
            next = p;
        }
    }
    return ops;
}
