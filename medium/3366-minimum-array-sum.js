// LeetCode 3366. Minimum Array Sum — Medium
// https://leetcode.com/problems/minimum-array-sum/
// Submission 2207250651 — Accepted, JavaScript

// My thinking:
// Each element is handled on its own — the two operations are each
// used at most once per element — so the only thing that carries
// between elements is how many of each operation I have spent. I keep
// a table dp[a][b], the smallest sum so far after spending a of
// operation 1 and b of operation 2, and for each new element I try all
// five choices: leave it, halve it (rounding up), subtract k if it is
// big enough, or do both — in both orders, because halving first and
// subtracting first can land on different values. The best entry over
// the whole table at the end is the answer.

/**
 * @param {number[]} nums
 * @param {number} k
 * @param {number} op1
 * @param {number} op2
 * @return {number}
 */
var minArraySum = function(nums, k, op1, op2) {
    const INF = Infinity;
    let dp = Array.from({length: op1 + 1}, () => new Array(op2 + 1).fill(INF));
    dp[0][0] = 0;
    for (const x of nums) {
        const ndp = Array.from({length: op1 + 1}, () => new Array(op2 + 1).fill(INF));
        for (let a = 0; a <= op1; a++) {
            for (let b = 0; b <= op2; b++) {
                const cur = dp[a][b];
                if (cur === INF) continue;
                // Leave it alone.
                ndp[a][b] = Math.min(ndp[a][b], cur + x);
                // Operation 1 only: halve, rounding up.
                if (a < op1) {
                    ndp[a + 1][b] = Math.min(ndp[a + 1][b], cur + Math.ceil(x / 2));
                }
                // Operation 2 only: subtract k, needs x >= k.
                if (b < op2 && x >= k) {
                    ndp[a][b + 1] = Math.min(ndp[a][b + 1], cur + x - k);
                }
                if (a < op1 && b < op2) {
                    // Both, operation 2 first then operation 1.
                    if (x >= k) {
                        ndp[a + 1][b + 1] = Math.min(ndp[a + 1][b + 1], cur + Math.ceil((x - k) / 2));
                    }
                    // Both, operation 1 first then operation 2.
                    if (Math.ceil(x / 2) >= k) {
                        ndp[a + 1][b + 1] = Math.min(ndp[a + 1][b + 1], cur + Math.ceil(x / 2) - k);
                    }
                }
            }
        }
        dp = ndp;
    }
    let ans = INF;
    for (const row of dp) for (const v of row) ans = Math.min(ans, v);
    return ans;
};
