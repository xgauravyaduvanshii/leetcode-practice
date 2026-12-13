// LeetCode 367. Valid Perfect Square — Easy
// https://leetcode.com/problems/valid-perfect-square/
// Submission 2213389095 — Accepted, TypeScript

// My thinking: Binary search for a number whose square equals the input,
// keeping the search in the range from 1 to the number itself.
function isPerfectSquare(num: number): boolean {
    let left = 1;
    let right = num;
    while (left <= right) {
        const mid = Math.floor((left + right) / 2);
        const sq = mid * mid;
        if (sq === num) {
            return true;
        } else if (sq < num) {
            left = mid + 1;
        } else {
            right = mid - 1;
        }
    }
    return false;
}
