// LeetCode 3882. Minimum XOR Path in a Grid — Medium
// https://leetcode.com/problems/minimum-xor-path-in-a-grid/
// Submission 2208864317 — Accepted, JavaScript (999/999)
//
// My thinking: same idea as the Python version — every grid
// value is below 1024, so every reachable path XOR is also
// below 1024. Each cell keeps the set of XOR values reachable
// on some path to it, inherited from its top and left
// neighbours with each value shifted by XOR-ing the cell's
// own value, and the answer is the smallest value reachable
// at the bottom-right cell.

/**
 * @param {number[][]} grid
 * @return {number}
 */
var minCost = function(grid) {
    const m = grid.length, n = grid[0].length;
    const dp = Array.from({length: m}, () =>
        Array.from({length: n}, () => new Set()));
    dp[0][0].add(grid[0][0]);
    for (let i = 0; i < m; i++) {
        for (let j = 0; j < n; j++) {
            if (i === 0 && j === 0) continue;
            const cur = dp[i][j];
            if (i > 0) for (const v of dp[i - 1][j]) cur.add(v ^ grid[i][j]);
            if (j > 0) for (const v of dp[i][j - 1]) cur.add(v ^ grid[i][j]);
        }
    }
    return Math.min(...dp[m - 1][n - 1]);
};
