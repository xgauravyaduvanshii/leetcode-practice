// LeetCode 326. Power of Three — Easy
// https://leetcode.com/problems/power-of-three/
// Submission 2213375097 — Accepted, TypeScript

// My thinking: A positive power of three divides cleanly by 3 all the way
// down to 1, with no other factors left over.
function isPowerOfThree(n: number): boolean {
    if (n <= 0) {
        return false;
    }
    while (n % 3 === 0) {
        n /= 3;
    }
    return n === 1;
}
