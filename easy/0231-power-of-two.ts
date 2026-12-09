// LeetCode 231. Power of Two — Easy
// https://leetcode.com/problems/power-of-two/
// Submission 2213344065 — Accepted, TypeScript

// My thinking: A positive power of two has exactly one set bit, so the
// number and one less than it share no bits.
function isPowerOfTwo(n: number): boolean {
    return n > 0 && (n & (n - 1)) === 0;
}
