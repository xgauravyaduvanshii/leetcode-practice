// LeetCode 3122. Minimum Number of Operations to Satisfy Conditions — Medium
// https://leetcode.com/problems/minimum-number-of-operations-to-satisfy-conditions/
// Submission 2206710359 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — per column, the
// cost of choosing a digit is the cells in it that are not that
// digit; then a DP over columns where each column's digit must
// differ from the previous column's.

function minimumOperations(grid: number[][]): number {
    const m = grid.length;
    const n = grid[0].length;
    const cost: number[][] = Array.from({ length: n }, () => new Array(10).fill(0));
    for (let j = 0; j < n; j++) {
        const cnt = new Array(10).fill(0);
        for (let i = 0; i < m; i++) {
            cnt[grid[i][j]]++;
        }
        for (let v = 0; v < 10; v++) {
            cost[j][v] = m - cnt[v];
        }
    }
    let dp = cost[0].slice();
    for (let j = 1; j < n; j++) {
        const ndp = new Array(10).fill(0);
        for (let v = 0; v < 10; v++) {
            let best = Infinity;
            for (let u = 0; u < 10; u++) {
                if (u !== v) best = Math.min(best, dp[u]);
            }
            ndp[v] = cost[j][v] + best;
        }
        dp = ndp;
    }
    return Math.min(...dp);
};
