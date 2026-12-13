// LeetCode 338. Counting Bits — Easy
// https://leetcode.com/problems/counting-bits/
// Submission 2213376906 — Accepted, TypeScript

// My thinking: The bit count of each number is the bit count of half of
// it plus its lowest bit, so build the answers in increasing order reusing
// earlier results.
function countBits(n: number): number[] {
    const result = new Array<number>(n + 1).fill(0);
    for (let i = 1; i <= n; i++) {
        result[i] = result[Math.floor(i / 2)] + (i % 2);
    }
    return result;
}
