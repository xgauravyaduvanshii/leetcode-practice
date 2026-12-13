// LeetCode 3290. Maximum Multiplication Score — Medium
// https://leetcode.com/problems/maximum-multiplication-score/
// Submission 2206979604 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — one pass over b, keeping
// the best score for each prefix of a; for each value I try it as the
// pick for a[j], scanning j from 3 down to 0 so a value is never used
// twice in one step.

function maxScore(a: number[], b: number[]): number {
    const NEG = -Infinity;
    const dp: number[] = [NEG, NEG, NEG, NEG];
    for (const x of b) {
        for (let j = 3; j >= 0; j--) {
            const prev = j === 0 ? 0 : dp[j - 1];
            if (prev !== NEG) {
                dp[j] = Math.max(dp[j], prev + a[j] * x);
            }
        }
    }
    return dp[3];
}
