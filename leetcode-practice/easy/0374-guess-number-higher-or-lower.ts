// LeetCode 374. Guess Number Higher or Lower — Easy
// https://leetcode.com/problems/guess-number-higher-or-lower/
// Submission 2213390504 — Accepted, TypeScript

// My thinking: Binary search using the provided guess function, moving
// right when the guess is too low and left when it is too high until the
// exact number is found.
function guessNumber(n: number): number {
    let left = 1;
    let right = n;
    while (left <= right) {
        const mid = Math.floor((left + right) / 2);
        const res = guess(mid);
        if (res === 0) {
            return mid;
        } else if (res === 1) {
            left = mid + 1;
        } else {
            right = mid - 1;
        }
    }
    return left;
}
