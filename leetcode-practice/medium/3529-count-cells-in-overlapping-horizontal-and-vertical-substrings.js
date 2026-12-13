// LeetCode 3529. Count Cells in Overlapping Horizontal and Vertical Substrings — Medium
// https://leetcode.com/problems/count-cells-in-overlapping-horizontal-and-vertical-substrings/
// Submission 2207681911 — Accepted, JavaScript (573/573)
//
// My thinking: same idea as the Python version — flatten the grid two
// ways: row-major for the horizontal direction (a horizontal substring
// wraps from the end of one row to the start of the next, which is
// exactly the row-major string) and column-major for the vertical
// direction. Find every occurrence of the pattern in each flattened
// string, and mark the covered cells with a difference array instead
// of touching each cell of each occurrence: diff[start] += 1 and
// diff[start + len] -= 1, then one prefix-sum pass tells which
// positions are covered. A cell counts when it is covered in both
// flattenings — row-major index r * n + c and column-major index
// c * m + r. That keeps the whole thing O(m * n) instead of
// O(occurrences * pattern length).
var countCells = function(grid, pattern) {
    const m = grid.length;
    const n = grid[0].length;
    const L = pattern.length;

    let h = "";
    for (let r = 0; r < m; r++) h += grid[r].join("");
    let v = "";
    for (let c = 0; c < n; c++) {
        for (let r = 0; r < m; r++) v += grid[r][c];
    }

    function coverage(s) {
        const diff = new Int32Array(s.length + 1);
        let start = 0;
        while (true) {
            const p = s.indexOf(pattern, start);
            if (p === -1) break;
            diff[p]++;
            diff[p + L]--;
            start = p + 1;
        }
        const covered = new Array(s.length).fill(false);
        let cur = 0;
        for (let i = 0; i < s.length; i++) {
            cur += diff[i];
            covered[i] = cur > 0;
        }
        return covered;
    }

    const hcov = coverage(h);
    const vcov = coverage(v);
    let count = 0;
    for (let c = 0; c < n; c++) {
        for (let r = 0; r < m; r++) {
            if (hcov[r * n + c] && vcov[c * m + r]) count++;
        }
    }
    return count;
};
