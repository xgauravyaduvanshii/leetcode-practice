// LeetCode 69. Sqrt(x) — Easy
// https://leetcode.com/problems/sqrtx/
// Submission 2213269169 — Accepted, TypeScript

// My thinking: Binary search the answer between 1 and x, keeping the
// largest mid whose square still fits.
function mySqrt(x: number): number {
    if (x < 2) {
        return x;
    }
    let left = 1;
    let right = Math.floor(x / 2);
    let answer = 1;
    while (left <= right) {
        const mid = Math.floor((left + right) / 2);
        if (mid * mid === x) {
            return mid;
        } else if (mid * mid < x) {
            answer = mid;
            left = mid + 1;
        } else {
            right = mid - 1;
        }
    }
    return answer;
}
