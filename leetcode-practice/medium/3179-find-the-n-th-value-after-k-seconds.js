// LeetCode 3179. Find the N-th Value After K Seconds — Medium
// https://leetcode.com/problems/find-the-n-th-value-after-k-seconds/
// Submission 2206753421 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — after k rounds
// of prefix sums the n-th value is the binomial coefficient
// C(n + k - 1, k), computed with Pascal's triangle mod 1e9+7.

var valueAfterKSeconds = function(n, k) {
    const MOD = 1000000007;
    const N = n + k - 1;
    const C = new Array(N + 1).fill(0);
    C[0] = 1;
    for (let i = 1; i <= N; i++) {
        for (let j = i; j > 0; j--) {
            C[j] = (C[j] + C[j - 1]) % MOD;
        }
    }
    return C[k];
};
