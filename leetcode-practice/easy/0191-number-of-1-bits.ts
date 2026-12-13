// LeetCode 191. Number of 1 Bits — Easy
// https://leetcode.com/problems/number-of-1-bits/
// Submission 2213321020 — Accepted, TypeScript

// My thinking: Count the set bits by repeatedly checking the lowest bit
// and shifting right until nothing remains.
function hammingWeight(n: number): number {
    let count = 0;
    while (n !== 0) {
        count += n & 1;
        n >>>= 1;
    }
    return count;
}
