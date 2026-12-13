// LeetCode 342. Power of Four — Easy
// https://leetcode.com/problems/power-of-four/
// Submission 2213378655 — Accepted, TypeScript

// My thinking: A power of four is a power of two whose single set bit
// sits at an even position, which the mask 0x55555555 selects.
function isPowerOfFour(n: number): boolean {
    return n > 0 && (n & (n - 1)) === 0 && (n & 0x55555555) !== 0;
}
