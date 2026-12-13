// LeetCode 461. Hamming Distance — Easy
// https://leetcode.com/problems/hamming-distance/
// Submission 2213428013 — Accepted, TypeScript

// My thinking: XOR the two numbers so differing bits become ones, then
// count the set bits in the result.
function hammingDistance(x: number, y: number): number {
    let n = x ^ y;
    let count = 0;
    while (n > 0) {
        count += n & 1;
        n >>= 1;
    }
    return count;
}
