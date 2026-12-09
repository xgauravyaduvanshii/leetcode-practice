// LeetCode 476. Number Complement — Easy
// https://leetcode.com/problems/number-complement/
// Submission 2213430160 — Accepted, TypeScript

// My thinking: Build a mask of ones as long as the binary length of the
// number, then XOR with the mask to flip exactly those bits.
function findComplement(num: number): number {
    let mask = 1;
    while (mask < num) {
        mask = (mask << 1) | 1;
    }
    return num ^ mask;
}
