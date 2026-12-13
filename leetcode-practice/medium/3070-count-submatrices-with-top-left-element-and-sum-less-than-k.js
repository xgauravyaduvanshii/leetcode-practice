// LeetCode 3070. Count Submatrices with Top-Left Element and Sum Less Than k — Medium
// https://leetcode.com/problems/count-submatrices-with-top-left-element-and-sum-less-than-k/
// Submission 2206409450 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — sweep the rows
// keeping each column's running sum, and across each row keep the
// running total, which is the sum of the top-left-anchored
// submatrix ending there; all values are non-negative, so once the
// total passes k in a row it only grows and the row can stop.
var countSubmatrices = function(grid, k) {
    const m = grid.length, n = grid[0].length;
    const colSums = new Array(n).fill(0);
    let ans = 0;
    for (let i = 0; i < m; i++) {
        let rowSum = 0;
        for (let j = 0; j < n; j++) {
            colSums[j] += grid[i][j];
            rowSum += colSums[j];
            if (rowSum <= k) ans++;
            else break;
        }
    }
    return ans;
};
