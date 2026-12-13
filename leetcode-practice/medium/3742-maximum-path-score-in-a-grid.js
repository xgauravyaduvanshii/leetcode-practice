// LeetCode 3742. Maximum Path Score in a Grid — Medium
// https://leetcode.com/problems/maximum-path-score-in-a-grid/
// Submission 2208286190 — Accepted, JavaScript (529/529)
//
// My thinking: a path visits m + n - 1 cells, so when
// k is at least that large the cost never binds and a
// plain max-score walk (best of top/left plus the cell)
// is enough. Otherwise I keep, for each cell, the best
// score for every exact cost up to k, rolling two rows:
// from the top or the left, shifted by the cell's cost
// (0 for a 0 cell, 1 otherwise), plus the cell's value.
// The answer is the best score at the last cell, or -1
// when no cost fits.

/**
 * @param {number[][]} grid
 * @param {number} k
 * @return {number}
 */
var maxPathScore = function(grid, k) {
    const m = grid.length, n = grid[0].length;
    const NEG = -1e9;
    if (k >= m + n - 1) {
        const dp = Array.from({length: m}, () => new Array(n).fill(0));
        for (let i = 0; i < m; i++) {
            for (let j = 0; j < n; j++) {
                if (i === 0 && j === 0) dp[i][j] = grid[i][j];
                else if (i === 0) dp[i][j] = dp[i][j - 1] + grid[i][j];
                else if (j === 0) dp[i][j] = dp[i - 1][j] + grid[i][j];
                else dp[i][j] = Math.max(dp[i - 1][j], dp[i][j - 1]) + grid[i][j];
            }
        }
        return dp[m - 1][n - 1];
    }
    const K = Math.min(k, m + n - 1);
    let prev = Array.from({length: n}, () => new Array(K + 1).fill(NEG));
    for (let i = 0; i < m; i++) {
        const cur = Array.from({length: n}, () => new Array(K + 1).fill(NEG));
        for (let j = 0; j < n; j++) {
            const v = grid[i][j];
            const cost = v === 0 ? 0 : 1;
            if (i === 0 && j === 0) {
                cur[j][0] = 0;
                continue;
            }
            const row = cur[j];
            for (let c = cost; c <= K; c++) {
                let best = NEG;
                if (i > 0) best = Math.max(best, prev[j][c - cost]);
                if (j > 0) best = Math.max(best, cur[j - 1][c - cost]);
                if (best !== NEG) row[c] = best + v;
            }
        }
        prev = cur;
    }
    const ans = Math.max(...prev[n - 1]);
    return ans === NEG ? -1 : ans;
};
