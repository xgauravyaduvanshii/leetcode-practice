// LeetCode 190. Reverse Bits — Easy
// https://leetcode.com/problems/reverse-bits/
// Submission 2213317198 — Accepted, TypeScript

// My thinking: Pull the lowest bit off n 32 times and push it onto the
// result, using unsigned shifts so the top bit is handled correctly.
// (In TypeScript the template uses number, not u32 as in Rust.)
function reverseBits(n: number): number {
    let result = 0;
    for (let i = 0; i < 32; i++) {
        result = (result << 1) | (n & 1);
        n >>>= 1;
    }
    return result >>> 0;
}
