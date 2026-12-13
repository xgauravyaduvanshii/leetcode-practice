// LeetCode 2787. Ways to Express an Integer as Sum of Powers — Medium
// https://leetcode.com/problems/ways-to-express-an-integer-as-sum-of-powers/
// Submission 2205286577 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — 0/1 knapsack
// DP over the powers 1^x, 2^x, ..., iterating the target
// downwards so each power is used at most once.
function numberOfWays(n: number, x: number): number {
    const MOD = 1e9 + 7;
    const dp = new Array(n + 1).fill(0);
    dp[0] = 1;
    for (let b = 1; ; b++) {
        const p = Math.pow(b, x);
        if (p > n) break;
        for (let s = n; s >= p; s--) {
            dp[s] = (dp[s] + dp[s - p]) % MOD;
        }
    }
    return dp[n];
}
