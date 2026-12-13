// LeetCode 263. Ugly Number — Easy
// https://leetcode.com/problems/ugly-number/
// Submission 2213358646 — Accepted, TypeScript

// My thinking: An ugly number is positive and, after dividing out every
// factor of 2, 3 and 5, leaves exactly 1.
function isUgly(n: number): boolean {
    if (n <= 0) {
        return false;
    }
    for (const factor of [2, 3, 5]) {
        while (n % factor === 0) {
            n /= factor;
        }
    }
    return n === 1;
}
