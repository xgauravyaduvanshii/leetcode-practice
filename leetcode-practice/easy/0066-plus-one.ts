// LeetCode 66. Plus One — Easy
// https://leetcode.com/problems/plus-one/
// Submission 2213265635 — Accepted, TypeScript

// My thinking: Walk from the last digit; a 9 becomes 0 and carries on,
// anything else just goes up by one, and all 9s means a new leading 1.
function plusOne(digits: number[]): number[] {
    for (let i = digits.length - 1; i >= 0; i--) {
        if (digits[i] < 9) {
            digits[i]++;
            return digits;
        }
        digits[i] = 0;
    }
    return [1, ...digits];
}
